
from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    Request,
    BackgroundTasks,
    Form
)

from fastapi.templating import Jinja2Templates
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select
from sqlalchemy.exc import IntegrityError

from app.utils.urlsafeToken.invitation import (
    generate_invitation_link,
    decode_invitation_token
)

from app.services.mails.emailhandler import EmailHandler
from app.services.get_user_data import get_current_user
from app.services.sessions import get_session

from app.models.users import User
from app.models.enums import Role
from app.models.staff_profiles import StaffProfiles

from passlib.context import CryptContext

templates = Jinja2Templates(directory="app/templates")

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

staff_invitation_router = APIRouter(
    prefix="/admin",
    tags=["admin"]
)


# 1. Send staff invitation email
@staff_invitation_router.post("/staff-invite")
async def staff_invitation(
    staff_email: str,
    background_tasks: BackgroundTasks,
    token_data=Depends(get_current_user),
    session: AsyncSession = Depends(get_session)
):

    # Check administrator authorization
    if token_data.get("role") != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only administrators can invite staff"
        )

    # Check whether the invited user already exists
    existing_user = await session.scalar(
        select(User).where(User.email == staff_email)
    )

    # Reject existing staff and administrators
    if existing_user and existing_user.role in [
        Role.STAFF,
        Role.ADMIN
    ]:
        raise HTTPException(
            status_code=400,
            detail="This user is already a staff member or administrator"
        )

    # Generate invitation link
    invitation_link = generate_invitation_link(staff_email)

    # Queue invitation email
    email_handler = EmailHandler()

    background_tasks.add_task(
        email_handler.send_staff_invitation_email,
        staff_email,
        invitation_link
    )

    return {
        "message": "Staff invitation email has been queued."
    }


# 2. Verify invitation token and display registration page
@staff_invitation_router.get("/staff-invite/verify")
async def verify_staff_invitation(
    request: Request,
    token: str
):

    try:
        invitation_data = decode_invitation_token(token)

        staff_email = invitation_data.get("email")

        if not staff_email:
            raise ValueError("Email missing from invitation token")

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid or expired invitation"
        )

    return templates.TemplateResponse(
        request=request,
        name="staff_invitation.html",
        context={
            "email": staff_email,
            "token": token
        }
    )


# 3. Accept invitation and create/upgrade staff account
@staff_invitation_router.post("/staff-invite/accept")
async def accept_staff_invitation(
    token: str = Form(...),
    full_name: str = Form(...),
    password: str = Form(...),
    confirm_password: str = Form(...),
    session: AsyncSession = Depends(get_session)
):

    # 1. Validate invitation token
    try:
        invitation_data = decode_invitation_token(token)

        staff_email = invitation_data.get("email")

        if not staff_email:
            raise ValueError("Email missing from invitation token")

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid or expired invitation"
        )

    # 2. Check whether the user already exists
    existing_user = await session.scalar(
        select(User).where(User.email == staff_email)
    )

    # 3. Existing customer: convert account to staff
    if existing_user:

        if existing_user.role != Role.CUSTOMER:
            raise HTTPException(
                status_code=409,
                detail="This account is already a staff member or administrator"
            )

        # Update customer role
        existing_user.role = Role.STAFF

        # Create corresponding staff profile
        new_staff_profile = StaffProfiles(
            user_id=existing_user.id
        )

        try:
            session.add(new_staff_profile)

            await session.commit()
            await session.refresh(existing_user)

        except IntegrityError:
            await session.rollback()

            raise HTTPException(
                status_code=409,
                detail="Unable to convert customer account to staff"
            )

        return {
            "message": "Customer account successfully converted to staff",
            "email": existing_user.email
        }

    # 4. New user: validate submitted information
    full_name = full_name.strip()

    if not full_name:
        raise HTTPException(
            status_code=400,
            detail="Full name cannot be empty"
        )

    if len(password) < 8:
        raise HTTPException(
            status_code=400,
            detail="Password must contain at least 8 characters"
        )

    if password != confirm_password:
        raise HTTPException(
            status_code=400,
            detail="Passwords do not match"
        )

    # 5. Hash password
    hashed_password = pwd_context.hash(password)

    # 6. Create new staff account
    new_staff = User(
        full_name=full_name,
        email=staff_email,
        hashed_password=hashed_password,
        role=Role.STAFF
    )

    try:
        session.add(new_staff)

        # Insert user and generate its ID
        await session.flush()

        # 7. Create corresponding staff profile
        new_staff_profile = StaffProfiles(
            user_id=new_staff.id
        )

        session.add(new_staff_profile)

        # 8. Commit both records
        await session.commit()
        await session.refresh(new_staff)

    except IntegrityError:
        await session.rollback()

        raise HTTPException(
            status_code=409,
            detail="Unable to create staff account"
        )

    return {
        "message": "Staff account and profile created successfully",
        "email": new_staff.email
    }