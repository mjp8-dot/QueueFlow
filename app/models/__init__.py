"""Import all SQLModel table classes to register their mappings and metadata."""

from app.models.staff_services import StaffServices
from app.models.users import User
from app.models.services import Services
from app.models.staff_profiles import StaffProfiles
from app.models.appointments import Appointments
from app.models.queue_entry import QueueEntry
from app.models.appointment_events import AppointmentEvent
from app.models.staff_working_hours import StaffWorkingHours
from app.models.staff_availability_exceptions import StaffAvailabilityExceptions
from app.models.resignation_requests import ResignationRequests
from app.models.staff_invitations import StaffInvitation
from app.models.organization_operating_hours import OrganizationOperatingHours

__all__ = [
    "AppointmentEvent",
    "Appointments",
    "OrganizationOperatingHours",
    "QueueEntry",
    "ResignationRequests",
    "Services",
    "StaffAvailabilityExceptions",
    "StaffInvitation",
    "StaffProfiles",
    "StaffServices",
    "StaffWorkingHours",
    "User",
]
