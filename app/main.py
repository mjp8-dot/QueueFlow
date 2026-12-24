from fastapi import FastAPI
from app.services import lifespan
from app.routes.auth.register import auth_router
from app.routes.auth.login import login_router
from app.routes.auth.me import me_router
from app.routes.auth.logout import logout_router
from app.routes.admin.promote import admin_promote_router
from app.routes.admin.staff_invitation import staff_invitation_router
from app.routes.admin.view_staff import view_staff_router
from app.routes.auth.change_password import change_password_router

app = FastAPI(title="QueueFlow", 
        lifespan=lifespan.lifespan
    )


app.include_router(auth_router)
app.include_router(login_router)
app.include_router(me_router)
app.include_router(logout_router)
app.include_router(admin_promote_router)
app.include_router(staff_invitation_router)
app.include_router(view_staff_router)
app.include_router(change_password_router)