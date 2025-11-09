# AI College Counselor - Firestore Schema

This document outlines the Firestore database schema for the AI College Counselor application.

## Collections

### `users`

This collection stores information about all users, both students and parents.

*   **Document ID:** `uid` (from Firebase Authentication)
*   **Fields:**
    *   `email`: (string) The user's email address.
    *   `role`: (string) "student" or "parent".
    *   `createdAt`: (timestamp) The timestamp when the user was created.
    *   `subscription`: (object) Information about the user's subscription.
        *   `status`: (string) "active", "inactive", "trialing", etc.
        *   `plan`: (string) The name of the subscription plan.
        *   `stripeCustomerId`: (string) The user's Stripe customer ID.
    *   `linkedAccounts`: (array of strings) An array of `uid`s of linked accounts. For a student, this would be their parent(s). For a parent, this would be their child(ren).

### `students`

This collection stores detailed information about each student.

*   **Document ID:** `uid` (from Firebase Authentication, same as in the `users` collection)
*   **Fields:**
    *   `firstName`: (string) The student's first name.
    *   `lastName`: (string) The student's last name.
    *   `highSchool`: (string) The student's high school.
    *   `graduationYear`: (number) The student's graduation year.
    *   `rawExperiences`: (array of objects) An array of the student's raw experiences.
        *   `title`: (string) The title of the experience.
        *   `description`: (string) A description of the experience.
    *   `cv`: (string) The generated CV.
    *   `collegeList`: (array of objects) An array of the colleges the student is applying to.
        *   `collegeName`: (string) The name of the college.
        *   `major`: (string) The student's intended major.
        *   `applicationStatus`: (string) "in_progress", "submitted", "accepted", etc.
        *   `deadlines`: (array of objects) An array of application deadlines.
            *   `name`: (string) The name of the deadline (e.g., "Early Action", "Regular Decision").
            *   `date`: (timestamp) The date of the deadline.
    *   `strategicPlan`: (string) The student's overall application strategy.

### `essays`

This collection stores the student's essay drafts and feedback.

*   **Document ID:** (auto-generated)
*   **Fields:**
    *   `studentId`: (string) The `uid` of the student who wrote the essay.
    *   `collegeName`: (string) The name of the college the essay is for.
    *   `prompt`: (string) The essay prompt.
    *   `drafts`: (array of objects) An array of essay drafts.
        *   `text`: (string) The text of the essay draft.
        *   `createdAt`: (timestamp) The timestamp when the draft was created.
        *   `feedback`: (array of objects) An array of feedback on the draft.
            *   `agentId`: (string) The ID of the agent that provided the feedback.
            *   `text`: (string) The feedback text.
            *   `createdAt`: (timestamp) The timestamp when the feedback was provided.

### `colleges`

This collection stores information about colleges and their application requirements.

*   **Document ID:** (auto-generated, or the college name)
*   **Fields:**
    *   `name`: (string) The name of the college.
    *   `majors`: (array of strings) A list of available majors.
    *   `applicationRequirements`: (object) Information about the college's application requirements.
        *   `essays`: (array of objects) An array of essay prompts.
            *   `prompt`: (string) The essay prompt.
            *   `wordLimit`: (number) The word limit for the essay.
        *   `deadlines`: (array of objects) An array of application deadlines.
            *   `name`: (string) The name of the deadline (e.g., "Early Action", "Regular Decision").
            *   `date`: (timestamp) The date of the deadline.
