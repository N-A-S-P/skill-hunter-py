from enum import StrEnum

from pydantic_core import core_schema


class LookupEnum(StrEnum):
    @classmethod
    def __get_pydantic_core_schema__(cls, source_type, handler):
        return core_schema.no_info_before_validator_function(
            cls._validate_name,
            core_schema.is_instance_schema(cls),
            json_schema_input_schema=core_schema.literal_schema(
                list(cls.__members__)
            ),
            serialization=core_schema.plain_serializer_function_ser_schema(
                lambda member: member.name,
                return_schema=core_schema.literal_schema(
                    list(cls.__members__)
                ),
                when_used="json",
            ),
        )

    @classmethod
    def _validate_name(cls, value):
        if isinstance(value, cls):
            return value

        if isinstance(value, str) and value in cls.__members__:
            return cls[value]

        raise ValueError(f"Invalid {cls.__name__}: {value}")


def to_lookup(enum_type: type[StrEnum]) -> list[dict[str, str]]:
    """
    Converts an enum type to a list of dictionaries with 'value' and 'label' keys.

    Args:
        enum_type (type[StrEnum]): The enum type to convert.

    Returns:
        list[dict[str, str]]: A list of dictionaries representing the enum values and labels.
    """
    return [{"value": member.name, "label": member.value} for member in enum_type]


class AddressType(LookupEnum):
    HQ = "Headquarters"
    WORK_LOCATION = "Office"
    MAILING = "Mailing"
    BILLING = "Billing"


class ApplicationStatus(LookupEnum):
    LEAD = "Lead"
    APPLIED = "Applied"
    SCREENING = "Screening"
    INTERVIEW = "Interview"
    OFFER = "Offer"
    REJECTED = "Rejected"
    GHOSTED = "Ghosted"
    ACCEPTED = "Accepted"
    WITHDREW = "Withdrawn"
    ARCHIVED = "Archived"


class CompanyType(LookupEnum):
    RECRUITING_AGENCY = "Recruiting Agency"
    STAFFING_FIRM = "Staffing Firm"
    HIRER = "Hirer"


class CompensationType(LookupEnum):
    HOURLY = "Hourly"
    ANNUAL = "Annual"


class ContactMethodContext(LookupEnum):
    PERSONAL = "Personal"
    WORK = "Work"
    OTHER = "Other"


class ContactMethodType(LookupEnum):
    EMAIL = "Email"
    PHONE = "Phone"
    LINKEDIN = "LinkedIn"
    WEBSITE = "Website"


class EntityType(LookupEnum):
    COMPANY = "Company"
    CONTACT = "Contact"
    ENGAGEMENT = "Engagement"
    INTERACTION = "Interaction"
    OPPORTUNITY = "Opportunity"


class EmploymentEndReason(LookupEnum):
    RESIGNED = "Resigned"
    LAID_OFF = "Laid Off"
    DISMISSED = "Dismissed"
    CONTRACT_COMPLETED = "Contract Completed"
    CONTRACT_TERMINATED = "Contract Terminated"
    MUTUAL_AGREEMENT = "Mutual Agreement"
    RETIRED = "Retired"
    OTHER = "Other"

class EmploymentType(LookupEnum):
    INTERNSHIP = "Internship"
    DIRECT_HIRE = "Direct Hire"
    CONTRACT = "Contract"
    CONTRACT_TO_HIRE = "Contract to Hire"


class InteractionType(LookupEnum):
    PHONE_CALL = "Phone Call"
    EMAIL = "Email"
    ONLINE_MEETING = "Online Meeting"
    IN_PERSON_MEETING = "In-Person Meeting"


class ProjectType(LookupEnum):
    ACADEMIC = "Academic"
    PERSONAL = "Personal"
    PROFESSIONAL = "Professional"
    OPEN_SOURCE = "Open Source"
    VOLUNTEER = "Volunteer"


class RelationshipType(LookupEnum):
    COWORKER = "Coworker"
    RECRUITER = "Recruiter"
    INTERVIEWER = "Interviewer"
    HIRING_MANAGER = "Hiring Manager"
    MANAGER = "Manager"
    CLIENT = "Client"
    VENDOR = "Vendor"
    REFERENCE = "Reference"


class TechnologyType(LookupEnum):
    DATABASE = "Database"
    FRAMEWORK = "Framework"
    LANGUAGE = "Language"
    LIBRARY = "Library"
    PLATFORM = "Platform"
    TOOL = "Tool"


class WorkLocation(LookupEnum):
    ONSITE = "Onsite"
    REMOTE = "Remote"
    HYBRID = "Hybrid"
