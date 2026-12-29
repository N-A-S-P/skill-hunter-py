# Skill Hunter - Domain

## Overview

Skill Hunter represents the job search process and an individual's professional contacts, employment opportunities, applications, engagements, competencies, and accomplishments.

The domain distinguishes between potential employment opportunities and actual professional engagments, while allowing the two to be associated when an opportunity results in employment.

## Organizations and Contacts

### Company

Represents an organization associated with the job search process or professional history.

A company may serve multiple roles, including hiring organizations, staffing firms, and recruiting agencies.

Companies may be associated with addresses, contacts, opportunities, and engagements.

### Address

Represents a physical or mailing address associated with a company.

An address belongs to a single company and may serve multiple purposes, such as a headquarters, work location, mailing address, or billing address.

An address may also be referenced by an engagement to identify the physical location where work is performed.

### Contact

Represents an individual associated with the user's professional network or job search.

A contact may have multiple contact methods and relationshipos with companies.

### Contact Method

Represents a means of communicating with a contact, such as an email address, telephone number, or professional networking profile.

Contact methods are categorized b7y type and context.

A contact may have multiple contact methods of the same type, but only one non-deleted contact method of each type may be designated as preferred.

### Company Contact

Represents the association between a contact and a company, allowing professional relationships to be recorded independently of the contact's personal information.

## Job Search

### Opportunity

Represents a potential employment position.

An opportunity records information about the position, including its associated company, description, compensation range, advertised work arrangement, and employment type.

Opportunities may also be associated with relevant skills and technologies.

An opportunity may exist without an application.

#### Business Rules

* Compensation values must be non-negative.
* Minimum compensation must not exceed maximum compensation.
* An opportunity may have at most one application.
* An opportunity may result in at most one engagement.

### Application

Represents an application submitted for an opportunity.

An application records the application date and current application status.

### Application History

Represents historical changes to an application's status.

Application history preserves the progression of an application through the job search process.

## Professional History

### Engagement

Represents an actual professional employment arrangement, including direct employment, internships, and contractual work.

An engagement may originate from an opportunity recorded within Skill Hunter or be created independently to represent historical employment.

An engagement records the position held, employment type, actual work arrangement, associated companies, start date, optional end date, and employment end reason.

An engagement may reference a specific company address to identify its physical work location.

The employment type and work arrangement of an engagement are maintained independently of those recorded on its associated opportunity, as the actual employment arrangement may differ from the advertised position.

### Business Rules

* An engagment myust be associated with at least one company fulfilling the `HIRER` role.
* Additional companies may participate in an engagement through role-based associatons.
* The end date must not precede the start date.
* An engagement may be associated with at most one opportunity.
* An engagement without an end date represents ongoing employment.
* An employment end reason is required when an engagement ends.
* A physical work address is optional.
* When specified, the work address must belong to one of the companies participating in the engagement.
* Remote engagements represent work-from-home arrangements and do not have an associated work address.

### Engagement Company

Represents the association between an engagement and a participating company.

Each association identifies the specific role fulfilled by the company during the engagement, such as a hiring organization, staffing firm, or recruiting agency.

The company's role within an engagement is recorded independently of its general company classifications.

This allows both direct employment and more complex contractual arrangements to be represented without imposing a fixed number of participating companies.

#### Examples

| Employment Arrangement | Company | Company Role |
| --- | --- | --- |
| Direct Hire | Cambridge Investment Research | Hirer |
| Contract | QCI | Staffing Firm |
| Contract | Corteva | Hirer |

#### Business Rules

* Each association belongs to a single engagement and a single company.
* Each association specifies one company role.
* A company may be associated with a particular engagement only once.

### Project

Represents a distinct body of work performed in a professional, personal or academic context.

A project may be associated with an engagement or exist independently.

Projects may record their purpose, description, the individual's role, relevant competencies, and accomplishments.

### Accomplishment

Represents a professional achievement or demonstration of competency.

Accomplishments follow the STAR framework:

* Situation
* Task
* Action
* Result

An accomplishment may be associated directly with an engagement or with a specific project.

#### Business Rules

* An accomplishment must belong to either an engagement or a project, but not both.
* Situation and task are optional.
* Action and result are required.

## Competencies

### Certification (planned)

Represents a formal professional credential issued by a certifying organization.

Certifications may provide evidence of knowledge or competency in specific skills, technologies, or professional disciplines.

Unlike skills and technologies, certifications may have an associated issuing organization, credential identifier, verification mechanism, and defined validity period.

### Skill

Represents a professional capability or area of knowledge thyat may be applied across multiple technologies, projects, and engagements.

Skills may be associatd with opportunities, engagements, and projects.

### Technology

Represents a programming language, framework, tool, or other technical resource.

Technologies may be associated with opportunities, engagements, and projects.

Each technology may have independent ratings for:

* Experience
* Proficiency
* Preference

These ratings distinguish familiarity with a technoloty, ability to use it, and willingness to work with it.

#### Business Rules
* Ratings range from 0 to 10, representing a five-star scale with half-star increments.
* An unrated value is distinct from a rating of zero.
* Active technology names must be unique, regardless of capitalization
* Active skill names must be unique, regardless of capitalization


### Competency Associations

Competencies may be associated with multiple domain entities.

Opportunity associations represent competencies relevant to a potential position.

Engagement associations represent competencies applied within a specific body of work.

Direct engagement associations and project associations are maintained independently

## Communication and Documentation

### Note

Represents supplementary information associated with another domain entity.

Notes may contain a subject and textual content.

The associated entity is identified through its entity type and identifier.

### Interaction (planned)

## Planned Domain Operations

### Opportunity Conversion

An opportunity may be converted into an engagement when it results in employment.

Conversion creates an engagement while preserving the original opportunity and its application history.

### Engagement Termination

An ongoing engagement may be ended by recording its end date and termination reason.

## Additional Documentation
* [Architecture](./Architecture.md)
* [Development](./Development.md)