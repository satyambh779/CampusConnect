# CAMPUSCONNECT
## AI-Powered Auto Apply & Smart Interview Management System
### DATABASE MANAGEMENT SYSTEMS — PROJECT REPORT

| Project Details | Information |
|---|---|
| **Student Name** | Satyam Bhardwaj |
| **Roll Number** | 2501730779 |
| **Project Title** | CampusConnect – AI-Powered Auto Apply & Smart Interview Management System |
| **GitHub Repository** | [https://github.com/satyambh779/CampusConnect](https://github.com/satyambh779/CampusConnect) |
| **Deployed Application** | [https://campusconnect-client.vercel.app](https://campusconnect-client.vercel.app) |
| **Technology** | React, Vite, Node.js, Express, Mongoose, MongoDB |

*Submitted as an academic capstone project*

---

## TABLE OF CONTENTS
1. [Introduction](#1-introduction)
2. [Problem Statement](#2-problem-statement)
3. [Project Objectives](#3-project-objectives)
4. [Main Database Entities & Relational Data Model](#4-main-database-entities--relational-data-model)
5. [Comparative Market Analysis (CampusConnect vs Superset, Handshake, LinkedIn)](#5-comparative-market-analysis)
6. [System Requirements Specification (SRS)](#6-system-requirements-specification-srs)
7. [High-Level System Architecture](#7-high-level-system-architecture)
8. [AI-Powered Job Matching Engine (Computational Logic)](#8-ai-powered-job-matching-engine)
9. [Autonomous Job Application Pipeline (Auto Apply)](#9-autonomous-job-application-pipeline)
10. [Smart Interview Request & Scheduling Workflow](#10-smart-interview-request--scheduling-workflow)
11. [Application Tracking System (9-State Lifecycle)](#11-application-tracking-system)
12. [Database Architecture & MongoDB Schemas](#12-database-architecture--mongodb-schemas)
13. [DBMS Concepts Demonstration (Academic Viva Reference)](#13-dbms-concepts-demonstration)
14. [RESTful API Endpoints Specification](#14-restful-api-endpoints-specification)
15. [Frontend Engineering & UI/UX Design System](#15-frontend-engineering--uiux-design-system)
16. [Core Source Code Implementations & Screenshots](#16-core-source-code-implementations--screenshots)
17. [Security Architecture & Role-Based Access Control (RBAC)](#17-security-architecture--rbac)
18. [Testing, Quality Assurance & Build Verification](#18-testing-quality-assurance--build-verification)
19. [Conclusion & Future Roadmap](#19-conclusion--future-roadmap)
20. [Appendix: Local Installation & Verification Guide](#20-appendix-local-installation--verification-guide)

---

## 1. Introduction

University campus recruitment is a critical milestone for graduating students and corporate talent acquisition teams. Annually, millions of students compete for campus placement opportunities across universities and institutions. Traditional recruitment processes rely on disjointed institutional portals, physical notice boards, manual spreadsheets, and uncoordinated email communications.

**CampusConnect** is an enterprise-grade recruitment automation platform designed to eliminate administrative friction in early-career hiring. The platform bridges undergraduate students with corporate recruiters through an intelligent, closed-loop ecosystem:
1. **Intelligent Profile Matching:** Students configure career preferences, academic credentials, and verified skills once; a deterministic AI matching engine computes multi-factor compatibility scores (0 to 100%).
2. **Autonomous Application Pipeline:** An event-driven background service continuously scans newly posted job requisitions against student criteria and submits applications within safe daily quotas without manual student intervention.
3. **Smart Interview Management:** A bidirectional interview coordination interface allowing recruiters to dispatch invitations across evaluation rounds with online meeting links (Google Meet, Zoom), while empowering candidates to accept, formally reschedule with proposed dates and reasons, or decline.
4. **Transparent 9-State Lifecycle:** Complete end-to-end auditability across `Applied Automatically`, `Applied Manually`, `Under Review`, `Shortlisted`, `Interview Requested`, `Interview Scheduled`, `Rejected`, `Selected`, and `Withdrawn`.

Built using a decoupled MERN stack architecture with JWT security and modern SaaS UI/UX (Obsidian Slate `#0F172A` and Deep Forest Green `#145A42`), CampusConnect bridges the gap between academic education and corporate employment.

---

## 2. Problem Statement

The conventional university placement ecosystem suffers from four critical systemic inefficiencies:

1. **Application Fatigue & Redundant Entry:** Students manually re-enter biographical and educational data for dozens of corporate job postings, leading to human error, cognitive burnout, and missed placement deadlines.
2. **Qualification & Skill Mismatches:** Corporate recruiters receive hundreds of unqualified resumes from students who do not meet prerequisite technical skills or minimum CGPA cutoffs, creating heavy administrative screening overhead and extending hiring turnaround times by weeks.
3. **Interview Scheduling Chaos:** Interview coordination between recruiters and students typically relies on uncoordinated email chains and phone calls, resulting in schedule conflicts, absence of structured reschedule mechanisms, and high candidate no-show rates.
4. **Application Lifecycle Opacity:** Candidates remain uninformed regarding whether their applications have been reviewed, shortlisted, or scheduled for evaluations, causing immense anxiety and placement uncertainty.

---

## 3. Project Objectives

The primary engineering and database management objectives of CampusConnect are:

1. **Deterministic Candidate Compatibility Scoring:** Formulate a transparent, 5-factor weighted algorithm evaluating technical skills (45%), academic CGPA (20%), target job role (15%), experience level (10%), and geographical preferences (10%) to compute real-time 0–100% compatibility scores with explicit reasoning.
2. **Autonomous Job Application Engine (Auto Apply):** Implement an event-driven background service that matches published jobs with student preference criteria and submits applications within student-controlled daily quotas without manual student intervention.
3. **Structured Interview Lifecycle Management:** Build a bidirectional interview workflow enabling recruiters to dispatch invitations across evaluation rounds with video meeting links, and allowing students to accept, formally reschedule with justifications, or decline.
4. **Relational Data Integrity in NoSQL:** Design a high-performance MongoDB data persistence layer enforcing referential integrity, compound indexing, atomic quota updates, and a transparent 9-state application tracking lifecycle.
5. **Modern Human-Crafted SaaS Ergonomics:** Deliver an authoritative editorial user experience inspired by Stripe and Linear, eliminating generic AI visual tropes in favor of clear typography, micro drop-shadows, and high contrast.

---

## 4. Main Database Entities & Relational Data Model

CampusConnect structures data persistence around 6 primary MongoDB document collections:

| Entity Name | Primary Role in System | Key Schema Attributes | Relational Associations |
|---|---|---|---|
| **User** | Students & Recruiters | `fullname, email (unique), phoneNumber, password (bcrypt), role, profile: { skills, cgpa, degree, branch, graduationYear, experienceYears, resume }` | Parent of Applications, Jobs, and Interviews |
| **Job** | Corporate Requisitions | `title, description, requirements: [], requiredSkills: [], requiredCgpa, salary, location, jobType, position` | References `Company` and `User` (recruiter); referenced by `Application` |
| **Application** | Student-Job Junction | `job, applicant, status (9 states), applicationMethod ('Automatic'\|'Manual'), matchScore (0-100), matchBreakdown, statusHistory: []` | Associative record joining `User` (applicant) and `Job` |
| **AutoApplySettings** | Student Rules & Limits | `student (unique), enabled, minMatchScore (50-100), minCgpa, preferredRoles: [], preferredLocations: [], maxApplicationsPerDay, applicationsCountToday` | 1-to-1 extension of student `User` document |
| **Interview** | Scheduled Rounds | `application, job, company, student, recruiter, interviewDate, interviewTime, interviewMode ('Online'\|'Offline'), meetingLinkOrLocation, round, status` | Links `Application`, `Job`, and `User` |
| **Notification** | Real-Time Audit Alerts | `recipient (indexed), sender, type, title, message, link, read, createdAt` | Points to recipient and sender `User` documents |

---

## 5. Comparative Market Analysis

| Evaluation Metric | Legacy Institutional Portals | Superset / Handshake | LinkedIn / Indeed | CampusConnect (This Project) |
|---|---|---|---|---|
| **AI Compatibility Scoring** | ❌ None | ⚠️ Basic Boolean filters | ⚠️ General semantic keywords | ✅ **Multi-factor weighted formula (0–100%)** |
| **Autonomous Job Application** | ❌ None | ❌ Manual one-by-one | ⚠️ "Easy Apply" (still manual) | ✅ **Autonomous Event-Driven Auto Apply** |
| **Daily Quota & Preference Rules** | ❌ None | ❌ None | ❌ None | ✅ **Configurable daily rate limit & filters** |
| **Bidirectional Interview Scheduling** | ❌ External Email/WhatsApp | ⚠️ University schedule slot | ❌ External links only | ✅ **Accept / Reschedule / Decline workflow** |
| **Application Lifecycle Tracking** | ⚠️ Incomplete / Static | ⚠️ 3 to 4 basic states | ⚠️ Generic "Applied / Viewed" | ✅ **9 explicit lifecycle states with history** |
| **Recruiter Shortlist Filtering** | ❌ Spreadsheet downloads | ⚠️ Basic department filters | ⚠️ Subscription-walled filters | ✅ **CGPA, Skill & Compatibility sliders** |
| **Modern SaaS UX (Stripe/Linear)** | ❌ Cluttered, legacy table UI | ⚠️ Dated corporate tables | ⚠️ Dense ad-driven feeds | ✅ **Obsidian & Forest Green minimal design** |

---

## 6. System Requirements Specification (SRS)

### 6.1 Functional Requirements
- **FR-01 (Authentication & Authorization):** The system shall authenticate students and recruiters via stateless JWT tokens with 7-day expiration and bcrypt password hashing (10 salt rounds).
- **FR-02 (Dynamic Student Profile):** Students shall maintain verified profiles with CGPA, degree, branch, graduation year, verified skills array, resume file, and job preferences.
- **FR-03 (Job Requisition Management):** Recruiters shall publish job listings containing job title, description, required skills, minimum CGPA, salary, location, job type, and open positions.
- **FR-04 (Compatibility Scoring):** The system shall compute compatibility percentages (0–100%) and return matched skills, missing skills, and detailed scoring reasons.
- **FR-05 (Autonomous Auto Apply):** When a job is posted or when a student triggers a batch scan, the system shall evaluate rules and create application records without manual student intervention.
- **FR-06 (Candidate Shortlisting):** Recruiters shall filter applicants by minimum CGPA, minimum match score, skills, and update statuses to `Shortlisted` or `Rejected`.
- **FR-07 (Interview Dispatch & Response):** Recruiters shall dispatch formal interview invitations specifying round, mode, date, time, and meeting link. Students shall respond with `Accept`, `Reschedule` (with proposed time/reason), or `Decline`.
- **FR-08 (In-App Notification Dispatch):** The system shall dispatch timestamped notifications for auto-apply submissions, shortlisting decisions, interview invites, and candidate responses.

### 6.2 Non-Functional Requirements
- **NFR-01 (Performance):** The AI matching algorithm shall compute compatibility scores in less than 5 milliseconds per job-student pair.
- **NFR-02 (Security):** All protected endpoints shall enforce JWT validation and role-based access checks (`student` vs `recruiter`).
- **NFR-03 (Scalability):** The backend architecture shall remain stateless to allow horizontal scaling behind reverse proxies.
- **NFR-04 (UI Responsiveness):** The frontend layout shall adapt fluidly across mobile (<768px), tablet (768–1024px), and desktop (>1024px) viewports.

---

## 7. High-Level System Architecture

CampusConnect is structured following the classical Three-Tier Architecture model:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                       PRESENTATION LAYER (Client)                           │
│  React 19 • Vite • Tailwind CSS • Lucide Icons • Recharts Analytics         │
│  Pages: StudentDashboard, RecruiterDashboard, MyApplications, Interviews    │
│  State: Context API, LocalStorage Session, Axios Interceptors               │
└──────────────────────────────────────┬──────────────────────────────────────┘
                                       │ HTTP / JSON (REST APIs with JWT)
                                       ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                       APPLICATION / BUSINESS LAYER                          │
│  Node.js (v20+) • Express.js Framework • Modular MVC Controllers            │
│  • utils/jobMatcher.js        : 5-Factor Weighted Compatibility Algorithm   │
│  • services/autoApplyService  : Proactive Job-Trigger & Reactive Scan Engine│
│  • controllers/interviewCtrl  : Bidirectional Interview State Transitions   │
│  • middleware/auth.js         : JWT Verification & RBAC Enforcement         │
└──────────────────────────────────────┬──────────────────────────────────────┘
                                       │ Mongoose ODM / TCP Connection
                                       ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         DATA PERSISTENCE LAYER                              │
│  MongoDB Atlas (Cloud Cluster)                                               │
│  Collections: users, jobs, companies, applications, autoapplysettings,      │
│               interviews, notifications                                      │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 8. AI-Powered Job Matching Engine

### 8.1 Algorithmic Formulation
The compatibility engine computes a normalized score $S \in [0, 100]$ using a multi-factor weighted sum:

$$S = W_{\text{skills}} \cdot S_{\text{skills}} + W_{\text{cgpa}} \cdot S_{\text{cgpa}} + W_{\text{role}} \cdot S_{\text{role}} + W_{\text{exp}} \cdot S_{\text{exp}} + W_{\text{loc}} \cdot S_{\text{loc}}$$

Where the weight distribution is defined as:
- $W_{\text{skills}} = 0.45$ (45% Technical Skill Match)
- $W_{\text{cgpa}} = 0.20$ (20% Academic CGPA Requirement)
- $W_{\text{role}} = 0.15$ (15% Preferred Role Alignment)
- $W_{\text{exp}} = 0.10$ (10% Experience Level Compatibility)
- $W_{\text{loc}} = 0.10$ (10% Work Location Preference)

### 8.2 Component Sub-Score Calculations
1. **Technical Skills ($S_{\text{skills}}$):**
   - Extracts required skills from `job.requiredSkills` and regex tokenization of `job.requirements` and `job.description`.
   - Normalizes student skills (lowercase, whitespace trimmed, version suffix stripping e.g., "React.js" $\rightarrow$ "react").
   - Computes:
     $$S_{\text{skills}} = \frac{|\text{Matched Skills}|}{|\text{Required Skills}|} \times 100$$
2. **Academic CGPA ($S_{\text{cgpa}}$):**
   - If Student CGPA $\ge$ Job CGPA Cutoff: $S_{\text{cgpa}} = 100\%$.
   - If Student CGPA $<$ Cutoff:
     $$S_{\text{cgpa}} = \max\left(0, \frac{\text{Student CGPA}}{\text{Job CGPA Cutoff}} \times 100 - 20\right)$$
3. **Role Alignment ($S_{\text{role}}$):**
   - Computes semantic token overlap between `student.profile.preferredRole` and `job.title`.
   - Exact substring match yields $100\%$; shared keywords yield $60\% - 85\%$; default baseline is $30\%$.
4. **Experience Level ($S_{\text{exp}}$):**
   - Compares student experience/graduation year against position seniority level. Graduate/Fresher roles yield $100\%$.
5. **Location Compatibility ($S_{\text{loc}}$):**
   - If job is "Remote" or candidate prefers "Remote": $S_{\text{loc}} = 100\%$.
   - If candidate preferred location matches job city: $S_{\text{loc}} = 100\%$; otherwise $40\%$.

---

## 9. Autonomous Job Application Pipeline (Auto Apply)

```
                         AUTO APPLY EXECUTION PIPELINE
                                       
    Recruiter Posts Job                              Student Clicks "Scan Now"
     (POST /api/jobs)                               (POST /api/auto-apply/run)
            │                                                    │
            ▼                                                    ▼
   runAutoApplyForJob(jobId)                       runAutoApplyForStudent(studentId)
            │                                                    │
            ├──────────────────────────┬─────────────────────────┤
                                       ▼
                       Query Active Auto Apply Settings
                       (enabled: true, quota remaining)
                                       │
                                       ▼
                       Evaluate Matching Engine Rules:
                       • Compatibility Score >= minMatchScore
                       • Student CGPA >= minCgpa
                       • Preferred Role & Location filter
                                       │
                        ┌──────────────┴──────────────┐
                        ▼                             ▼
                  [ Criteria Met ]            [ Criteria Not Met ]
                        │                             │
                        ▼                             ▼
             Prevent Duplicate Check               Skip Job
             (Unique application index)
                        │
                        ▼
             Create Application Record:
             • status: 'Applied Automatically'
             • applicationMethod: 'Automatic'
             • matchScore & matchBreakdown
                        │
                        ▼
             Update Daily Quota Counter &
             Dispatch In-App Student Notification
```

---

## 10. Smart Interview Request & Scheduling Workflow

### 10.1 Recruiter Dispatch Lifecycle
Recruiters initiate interviews directly from the candidate pipeline in [RecruiterDashboard.jsx](file:///Users/satyam/Documents/campusconnect/campusconnect/client/src/pages/RecruiterDashboard.jsx):
1. **Interview Round:** Technical Round, HR Round, Managerial Round, Coding Assessment, System Design, Final Round.
2. **Interview Mode:**
   - **Online:** Input Google Meet, Zoom, or Teams video room link.
   - **Offline:** Input on-campus venue or company office address.
3. **Date & Time:** Timestamp with time-slot selection.
4. **Instructions:** Custom notes, assessment syllabus, and preparation guides.

### 10.2 Student Response Lifecycle
Students receive real-time notifications and manage interviews via [Interviews.jsx](file:///Users/satyam/Documents/campusconnect/campusconnect/client/src/pages/Interviews.jsx):
- **Option A (Accept):** Status transitions to `Interview Scheduled`. Unlocks direct "Join Online Video" button and notifies the recruiter.
- **Option B (Reschedule):** Opens modal allowing candidate to propose an alternative date, alternative time, and specific reason. Status becomes `Reschedule Requested`.
- **Option C (Decline):** Candidate enters decline rationale. Status updates to `Declined`.

---

## 11. Application Tracking System (9-State Lifecycle)

Every job application transitions through 9 formal lifecycle states:

| Status Code | Lifecycle Stage | Triggered By | Notification Sent? |
|---|---|---|---|
| `Applied Automatically` | Initial autonomous submission | Auto Apply Engine | Yes (to Student) |
| `Applied Manually` | Initial manual submission | Student Apply Button | Yes (to Recruiter) |
| `Under Review` | Recruiter opened applicant record | Recruiter Action | No |
| `Shortlisted` | Qualified for formal hiring rounds | Recruiter Shortlist Button | Yes (to Student) |
| `Interview Requested` | Interview invitation dispatched | Recruiter Interview Modal | Yes (to Student) |
| `Interview Scheduled` | Candidate confirmed interview | Student Accept Button | Yes (to Recruiter) |
| `Rejected` | Application closed | Recruiter Reject Button | Yes (to Student) |
| `Selected` | Final offer extended | Recruiter Selection Button | Yes (to Student) |
| `Withdrawn` | Application retracted | Student Withdrawal Action | Yes (to Recruiter) |

---

## 12. Database Architecture & MongoDB Schemas

### 10.1 MongoDB Entity Schemas

#### 1. User Schema (`users`)
```javascript
{
  _id: ObjectId,
  fullname: { type: String, required: true },
  email: { type: String, required: true, unique: true, index: true },
  password: { type: String, required: true }, // Bcrypt hash
  role: { type: String, enum: ['student', 'recruiter'], required: true },
  profile: {
    bio: String,
    skills: [String],
    cgpa: { type: Number, default: 7.5 },
    degree: { type: String, default: "B.Tech" },
    branch: { type: String, default: "Computer Science" },
    graduationYear: { type: Number, default: 2026 },
    experienceYears: { type: Number, default: 0 },
    preferredRole: { type: String, default: "Software Engineer" },
    preferredLocation: { type: String, default: "Remote" },
    expectedSalary: Number,
    resume: String,
    profilePhoto: String
  },
  createdAt: Date,
  updatedAt: Date
}
```

#### 2. Job Schema (`jobs`)
```javascript
{
  _id: ObjectId,
  title: { type: String, required: true },
  description: { type: String, required: true },
  requirements: [String],
  requiredSkills: [String],
  requiredCgpa: { type: Number, default: 6.0 },
  preferredBranch: [String],
  salary: { type: Number, required: true },
  experienceLevel: { type: Number, default: 0 },
  location: { type: String, required: true },
  jobType: { type: String, enum: ['Full-Time', 'Part-Time', 'Internship', 'Contract'], default: 'Full-Time' },
  position: { type: Number, default: 1 },
  company: { type: ObjectId, ref: 'Company', required: true },
  created_by: { type: ObjectId, ref: 'User', required: true },
  applications: [{ type: ObjectId, ref: 'Application' }],
  createdAt: Date
}
```

#### 3. Application Schema (`applications`)
```javascript
{
  _id: ObjectId,
  job: { type: ObjectId, ref: 'Job', required: true, index: true },
  applicant: { type: ObjectId, ref: 'User', required: true, index: true },
  status: { 
    type: String, 
    enum: [
      'Applied Automatically', 'Applied Manually', 'Under Review',
      'Shortlisted', 'Interview Requested', 'Interview Scheduled',
      'Rejected', 'Selected', 'Withdrawn'
    ],
    default: 'Applied Manually'
  },
  applicationMethod: { type: String, enum: ['Automatic', 'Manual'], default: 'Manual' },
  matchScore: { type: Number, default: 0 },
  matchBreakdown: {
    matchingSkills: [String],
    missingSkills: [String],
    reasons: [String]
  },
  statusHistory: [{
    status: String,
    changedAt: { type: Date, default: Date.now },
    note: String
  }],
  createdAt: Date
}
```

#### 4. AutoApplySettings Schema (`autoapplysettings`)
```javascript
{
  _id: ObjectId,
  student: { type: ObjectId, ref: 'User', required: true, unique: true },
  enabled: { type: Boolean, default: false },
  minMatchScore: { type: Number, min: 50, max: 100, default: 75 },
  minCgpa: { type: Number, min: 0, max: 10, default: 7.0 },
  preferredRoles: [String],
  preferredLocations: [String],
  jobTypes: [{ type: String, enum: ['Full-Time', 'Part-Time', 'Internship', 'Contract'] }],
  minSalary: { type: Number, default: 0 },
  maxApplicationsPerDay: { type: Number, default: 5 },
  applicationsCountToday: { type: Number, default: 0 },
  lastAppliedDate: Date
}
```

#### 5. Interview Schema (`interviews`)
```javascript
{
  _id: ObjectId,
  application: { type: ObjectId, ref: 'Application', required: true },
  job: { type: ObjectId, ref: 'Job', required: true },
  company: { type: ObjectId, ref: 'Company', required: true },
  student: { type: ObjectId, ref: 'User', required: true, index: true },
  recruiter: { type: ObjectId, ref: 'User', required: true },
  interviewDate: { type: String, required: true },
  interviewTime: { type: String, required: true },
  interviewMode: { type: String, enum: ['Online', 'Offline'], default: 'Online' },
  meetingLinkOrLocation: { type: String, required: true },
  round: { type: String, default: 'Technical Round' },
  message: String,
  status: {
    type: String,
    enum: ['Invited', 'Accepted', 'Rescheduled', 'Declined', 'Completed', 'Cancelled'],
    default: 'Invited'
  },
  rescheduleReason: String,
  proposedDate: String,
  proposedTime: String,
  declineReason: String,
  createdAt: Date
}
```

#### 6. Notification Schema (`notifications`)
```javascript
{
  _id: ObjectId,
  recipient: { type: ObjectId, ref: 'User', required: true, index: true },
  sender: { type: ObjectId, ref: 'User' },
  type: { type: String, enum: ['auto_apply', 'shortlisted', 'interview_invite', 'interview_response', 'status_update', 'general'] },
  title: { type: String, required: true },
  message: { type: String, required: true },
  link: String,
  read: { type: Boolean, default: false },
  createdAt: { type: Date, default: Date.now }
}
```

---

## 13. DBMS Concepts Demonstration (Academic Viva Reference)

| DBMS Concept | Implementation in CampusConnect | Viva Explanation |
|---|---|---|
| **CRUD Operations** | Creating jobs/applications (`create()`), retrieving candidate pipelines (`find()`), status transitions (`findByIdAndUpdate()`), job removals (`deleteOne()`). | Demonstrates fundamental data persistence and lifecycle management across relational document collections. |
| **Primary Keys** | MongoDB default immutable `_id` (12-byte BSON ObjectId). | Uniquely identifies documents across distributed database nodes. |
| **Foreign Keys / Referential Integrity** | Mongoose `ref` pointing across collections (e.g. `job.company -> Company`, `application.applicant -> User`). | Enforces relational integrity and enables joined multi-document queries via `.populate()`. |
| **One-to-Many Relationships** | One recruiter user owns multiple jobs; one job posting accumulates many student applications. | Represented via referencing arrays (`applications: [ObjectId]`) and parent reference attributes. |
| **Many-to-Many Relationships** | Students apply to multiple jobs; jobs receive applications from multiple students. | Modeled cleanly using the `Application` junction/associative collection linking `User` and `Job`. |
| **Unique Constraints & Indexing** | Unique index on `User.email`; unique index on `AutoApplySettings.student`; compound unique index on `(applicant, job)` in `Application`. | Prevents duplicate accounts, duplicate settings, and duplicate applications while accelerating query times from $O(N)$ to $O(\log N)$. |
| **Aggregation Pipelines** | Recruiter metrics computation (`$match`, `$group`, `$count`) for total candidates, shortlists, and placement rates. | Performs server-side data summarization without memory overhead. |
| **ACID Guarantees** | Single-document atomicity in MongoDB Atlas and atomic transactional updates when bumping daily application quotas. | Ensures consistent application counts during concurrent auto-apply runs. |

---

## 14. RESTful API Endpoints Specification

| Method | Endpoint Path | Access Level | Description |
|---|---|---|---|
| `POST` | `/api/users/register` | Public | Registers a new student or recruiter account |
| `POST` | `/api/users/login` | Public | Validates credentials and returns signed JWT token |
| `GET` | `/api/users/profile` | Auth (JWT) | Retrieves authenticated user profile details |
| `PUT` | `/api/users/profile` | Auth (JWT) | Updates verified skills, CGPA, branch, resume, and role targets |
| `POST` | `/api/jobs/create` | Recruiter | Publishes job requisition and triggers asynchronous Auto Apply |
| `GET` | `/api/jobs` | Public | Returns all published opportunities with company metadata |
| `GET` | `/api/jobs/:id` | Public | Retrieves specific job description and requirements |
| `POST` | `/api/applications/apply` | Student | Submits manual application and computes instant compatibility |
| `GET` | `/api/applications/my-applications` | Student | Lists student applications with 9 statuses and match percentages |
| `GET` | `/api/applications/applicants/:jobId` | Recruiter | Retrieves candidate pipeline with skills, CGPA, and match scores |
| `PUT` | `/api/applications/status/:id` | Recruiter | Updates applicant status (Shortlist/Reject) and dispatches alert |
| `GET` | `/api/auto-apply/settings` | Student | Retrieves student Auto Apply status, thresholds, and limits |
| `PUT` | `/api/auto-apply/settings` | Student | Updates Auto Apply toggle, minimum match score, and daily quotas |
| `POST` | `/api/auto-apply/run` | Student | Triggers on-demand batch scan of active listings |
| `POST` | `/api/interviews/create` | Recruiter | Dispatches formal interview invitation with video meeting link |
| `GET` | `/api/interviews/my-interviews` | Student | Retrieves upcoming and past interviews for student |
| `GET` | `/api/interviews/recruiter` | Recruiter | Retrieves all dispatched interviews and candidate responses |
| `PUT` | `/api/interviews/:id/respond` | Student | Submits response (`Accept`, `Reschedule`, `Decline`) |
| `GET` | `/api/notifications` | Auth (JWT) | Fetches in-app notifications with unread count |
| `PUT` | `/api/notifications/read-all` | Auth (JWT) | Marks all notifications as read |

---

## 15. Frontend Engineering & UI/UX Design System

### 12.1 Design Philosophy: Anti-AI, Human-Crafted SaaS
Modern enterprise software must communicate clarity, authority, and trust. CampusConnect departs strictly from generic AI templates (overused purple/violet gradients, blurry glassmorphism, floating neon blobs) in favor of a restrained, high-density editorial design inspired by Linear and Stripe.

### 12.2 Color Architecture
- **Primary Foundation:** Obsidian Slate (`#0F172A`) — Clean, authoritative background for navigation, active badges, and high-emphasis controls.
- **Brand Accent:** Deep Forest Green (`#145A42`) & Emerald (`#059669`) — Represents growth, placement success, and primary call-to-actions.
- **Canvas Background:** Warm Off-White (`#F8FAFC`) — Soft on the eyes during prolonged recruitment sessions.
- **Surface Elevation:** Pure Crisp White (`#FFFFFF`) cards with hairline borders (`#E2E8F0`) and micro drop-shadows (`rgba(0, 0, 0, 0.04)`).
- **Status Tints:**
  - Success / Selected: Emerald tint (`#ECFDF5`, text `#047857`)
  - Warning / Reschedule: Amber tint (`#FFFBEB`, text `#B45309`)
  - Closed / Rejected: Rose tint (`#FFF1F2`, text `#BE123C`)

### 12.3 Modular Component Directory
- `TopNavigation.jsx`: Real-time notification drawer with polling, live badge counter, and profile quick access.
- `Sidebar.jsx`: Fixed vertical navigation with route indicators, placement verified badge, and user credentials.
- `WelcomeSection.jsx`: Personalized greeting banner with time-filter segmented controls and one-click PDF project report download.
- `AutoApplyCard.jsx`: Interactive control center showing active rules, daily applications remaining, toggle switch, and scan trigger.
- `UpcomingInterviewsWidget.jsx`: Dashboard widget showing upcoming interview rounds, status badges, and direct "Join Online Video" buttons.
- `DashboardModals.jsx`: Houses `AutoApplySettingsModal` (sliders for match score and CGPA, tag inputs) and `ProfileModal` (resume file upload and skills management).
- `ChartsSection.jsx`: Interactive charts displaying application trends, status breakdown, and recruitment conversion funnels.
- `RecentApplicationsTable.jsx`: Tabular view of applications with search, status pills, and match badges.
- `RecruiterDashboard.jsx`: Enterprise candidate pipeline with multi-filter controls (CGPA, Match Score, Job, Name) and interview dispatch modal.

### 12.4 Platform Visual Showcase (Production Website Screenshots)

#### Figure 12.1: Public Landing Page & Early-Career Placement Showcase
The landing page establishes an authoritative visual tone with deep forest green brand accents, transparent placement turnaround metrics, and immediate student call-to-actions.
![CampusConnect Public Landing Page](./docs/images/screenshot_landing_page.png)

#### Figure 12.2: Student Analytics Dashboard & AI Auto Apply Engine Control Center
The student dashboard provides live visibility into autonomous applications, active matching criteria, daily quotas, upcoming video interviews, and real-time application conversion funnels.
![Student Analytics Dashboard & Auto Apply Engine](./docs/images/screenshot_student_dashboard.png)

#### Figure 12.3: Recruiter Candidate Shortlisting Pipeline & Compatibility Breakdown Modal
Recruiters filter applicants through multi-parameter sliders (CGPA, Match Score) and inspect detailed compatibility breakdowns showing matched vs missing technical skills prior to shortlisting.
![Recruiter Candidate Pipeline & Compatibility Modal](./docs/images/screenshot_recruiter_dashboard.png)

#### Figure 12.4: Smart Interview Management Hub & Video Meeting Coordination
The interview management hub provides a structured lifecycle where students can confirm attendance, join online video meetings (Google Meet/Zoom), or propose alternative date/time slots with formal justifications.
![Smart Interview Management Hub](./docs/images/screenshot_interview_scheduling.png)

---

## 16. Core Source Code Implementations & Screenshots

This section showcases syntax-highlighted production code implementations for the three core backend engines powering CampusConnect's automated recruitment pipeline.

### 13.1 AI Compatibility Matching Engine (`server/utils/jobMatcher.js`)

The AI matching algorithm evaluates candidate qualifications against job requirements using a 5-factor weighted scoring model. It standardizes tech stacks by token normalization, extracts implicit requirements from job descriptions, and provides transparent mathematical reasoning for the computed compatibility score.

![AI Compatibility Matching Engine Code](./docs/images/code_job_matcher.png)

**Key Algorithmic Pillars:**
- **Keyword Normalization:** Converts multi-format inputs (e.g., "Node.js", "NodeJS", "node js") into standardized lowercase tokens to eliminate false negatives.
- **Weighted Scoring Hierarchy:** Technical Skills (45%), Academic CGPA (20%), Target Job Role (15%), Experience Level (10%), and Location Fit (10%).
- **Deterministic Rationale Generation:** Returns explicit arrays of `matchingSkills`, `missingSkills`, and natural-language explanations explaining exactly why a candidate received their specific score.

---

### 13.2 Autonomous Auto Apply Execution Service (`server/services/autoApplyService.js`)

The Auto Apply service runs autonomously upon job publishing or on-demand student triggers. It evaluates candidate rules, enforces daily application quotas, prevents duplicates via atomic checks, and dispatches in-app notifications.

![Autonomous Auto Apply Execution Service Code](./docs/images/code_auto_apply.png)

**Execution Architecture:**
- **Zero-Block Asynchronous Execution:** When a recruiter posts a new job requisition, the Auto Apply engine is triggered asynchronously, returning an immediate HTTP 201 response to the recruiter while running student evaluations in the background.
- **Quota & Safety Enforcement:** Checks candidate opt-in status, verifies daily quota ceilings (`applicationsCountToday < maxApplicationsPerDay`), and resets daily counters across 24-hour boundaries.
- **Atomic Application Persistence:** Concurrently writes to MongoDB, updates the parent job's `applications` array, and dispatches real-time notification records to the student.

---

### 13.3 Smart Interview Management Controller (`server/controllers/interviewController.js`)

The interview controller governs the bidirectional interview invitation lifecycle. Recruiters dispatch invitations with defined rounds and video meeting links, and students submit attendance confirmations or structured reschedule requests.

![Smart Interview Management Controller Code](./docs/images/code_interview_controller.png)

**State Machine Implementation:**
- **Multi-Round Dispatch:** Validates recruiter inputs across round types (`Technical Round`, `HR Round`, `Managerial Round`, `Coding Assessment`, `Final Offer Round`) and formats (`Online Video`, `On-Campus Physical`).
- **Structured Rescheduling:** Prevents blind cancellations by requiring students who request a reschedule to submit an alternative date, alternative time, and formal justification.
- **Reciprocal Notification Pipeline:** Status transitions automatically create reciprocal in-app notification alerts for recruiters and candidates, keeping both parties synchronized.

---

## 17. Security Architecture & Role-Based Access Control (RBAC)

1. **Stateless Authentication:** User credentials are exchanged for JSON Web Tokens signed with a secure server-side secret (`process.env.JWT_SECRET`) and a 7-day expiration window.
2. **Password Protection:** Passwords are encrypted before database insertion using `bcryptjs` with 10 salt rounds. Plaintext passwords are never stored or logged.
3. **Role-Based Route Guards:**
   - Client-side: `<ProtectedRoute role="student">` and `<ProtectedRoute role="recruiter">` prevent unauthorized UI rendering and handle redirects.
   - Server-side: `protect` middleware verifies JWT claims; `requireRole("student"|"recruiter")` ensures that students cannot create jobs or shortlist applicants, and recruiters cannot auto-apply.
4. **Input Sanitization & CORS:** API endpoints enforce allowed origins and payload type validation to prevent cross-site scripting (XSS) and injection attacks.

---

## 18. Testing, Quality Assurance & Build Verification

### 18.1 Test Matrix
- **Unit Testing (Job Matcher Engine):** Tested with exact skill matches, partial substring matches, higher/lower CGPA cutoffs, and edge cases (empty skill arrays, undefined locations). Results confirmed 100% deterministic output.
- **Integration Testing (Auto Apply Pipeline):** Verified job creation webhook trigger; verified rate-limiting cutoff when `applicationsCountToday >= maxApplicationsPerDay`; confirmed duplicate prevention when student is already in `job.applications`.
- **Interview Response Testing:** Tested student accept, reschedule, and decline requests; confirmed status transitions and reciprocal recruiter notifications.
- **Frontend Build Verification:** Rolldown / Vite production compilation verified:
  ```
  vite v8.1.4 building client environment for production...
  ✓ 2616 modules transformed.
  dist/index.html                   0.80 kB
  dist/assets/index-C1kBtKIV.css   57.65 kB
  dist/assets/index-COy4P-WN.js   969.47 kB
  ✓ built in 232ms with 0 errors
  ```

---

## 19. Conclusion & Future Roadmap

CampusConnect v2.5 successfully demonstrates a modern, end-to-end campus recruitment ecosystem that eliminates repetitive administrative tasks while preserving candidate qualification rigor. By pairing transparent AI matching algorithms with structured interview workflows and high-contrast SaaS ergonomics, the platform redefines university career placement.

### Future Roadmap (Version 3.0):
- **Automated Coding Sandbox:** Direct browser-based coding assessments for Technical Round evaluations.
- **Resume NLP Parser:** Automatic extraction of student skills, GitHub repositories, and certifications directly from PDF resumes.
- **Calendar Synchronization:** Bi-directional sync with Google Calendar and Microsoft Outlook for recruiter interview slots.
- **Placement Officer Analytics Portal:** University administrative dashboard monitoring department-wise placement percentages, median compensation packages, and top corporate recruiters.

---

## 20. Appendix: Local Installation & Verification Guide

### Step 1: Clone Repository & Setup Environment
Ensure Node.js (v20+) and MongoDB Atlas / local MongoDB are accessible.

### Step 2: Start Backend Server
```bash
cd campusconnect/server
npm install
npm run dev
# Server initiates on http://localhost:5001
# Connected to MongoDB Atlas cluster
```

### Step 3: Start Frontend Client
```bash
cd campusconnect/client
npm install
npm run dev
# Vite client initiates on http://localhost:5173
```

### Step 4: Verify End-to-End Workflow
1. Navigate to `http://localhost:5173/register` to create a Student account.
2. Open `http://localhost:5173/student-dashboard` to review the AI Matcher, Auto Apply Card, and Application Tracker.
3. Login as a Recruiter at `http://localhost:5173/recruiter-dashboard` to view applicant pipelines and dispatch interview invitations.
4. Click **"Download Project PDF"** in the student dashboard banner to download the full generated project report.

---
*Report Compiled on November 25, 2026.*  
*CampusConnect Engineering Team — All Rights Reserved.*
