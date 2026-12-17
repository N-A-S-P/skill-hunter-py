from enum import StrEnum


def to_lookup(enum_type: type[StrEnum]) -> list[dict[str, str]]:
    """
    Converts an enum type to a list of dictionaries with 'value' and 'label' keys.

    Args:
        enum_type (type[StrEnum]): The enum type to convert.

    Returns:
        list[dict[str, str]]: A list of dictionaries representing the enum values and labels.
    """
    return [{"value": member.name, "label": member.value} for member in enum_type]


class AddressType(StrEnum):
    HQ = "Headquarters"
    WORK_LOCATION = "Office"
    MAILING = "Mailing"
    BILLING = "Billing"


class CompanyType(StrEnum):
    RECRUITING_AGENCY = "Recruiting Agency"
    STAFFING_FIRM = "Staffing Firm"
    HIRER = "Hirer"


class ContactMethodContext(StrEnum):
    PERSONAL = "Personal"
    WORK = "Work"
    OTHER = "Other"


class ContactMethodType(StrEnum):
    EMAIL = "Email"
    PHONE = "Phone"
    LINKEDIN = "LinkedIn"
    WEBSITE = "Website"


class EntityType(StrEnum):
    COMPANY = "Company"
    CONTACT = "Contact"
    ENGAGEMENT = "Engagement"
    INTERACTION = "Interaction"
    OPPORTUNITY = "Opportunity"


class InteractionType(StrEnum):
    PHONE_CALL = "Phone Call"
    EMAIL = "Email"
    ONLINE_MEETING = "Online Meeting"
    IN_PERSON_MEETING = "In-Person Meeting"


class OpportunityStatus(StrEnum):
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


class OpportunityType(StrEnum):
    DIRECT_HIRE = "Direct Hire"
    CONTRACT = "Contract"
    CONTRACT_TO_HIRE = "Contract to Hire"


class RelationshipType(StrEnum):
    COWORKER = "Coworker"
    RECRUITER = "Recruiter"
    INTERVIEWER = "Interviewer"
    HIRING_MANAGER = "Hiring Manager"
    MANAGER = "Manager"
    CLIENT = "Client"
    VENDOR = "Vendor"
    REFERENCE = "Reference"


class WorkLocation(StrEnum):
    ONSITE = "Onsite"
    REMOTE = "Remote"
    HYBRID = "Hybrid"
