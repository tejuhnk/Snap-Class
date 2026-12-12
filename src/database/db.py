from src.database.config import supabase
import bcrypt


# ============================================================
# PASSWORD FUNCTIONS
# ============================================================

# Converts a plain-text password into a secure hashed password
def hash_pass(pwd):

    return bcrypt.hashpw(
        pwd.encode(),       # Convert password string into bytes
        bcrypt.gensalt()    # Generate a random salt for security
    ).decode()              # Convert hashed bytes back into string for database storage


# Checks whether the entered password matches the stored hash
def check_pass(pwd, hashed):

    return bcrypt.checkpw(
        pwd.encode(),       # Convert entered password into bytes
        hashed.encode()     # Convert stored hash into bytes
    )


# ============================================================
# TEACHER FUNCTIONS
# ============================================================

# Checks whether a teacher with the given username already exists
def check_teacher_exists(username):

    # Fetch only the username column for the matching teacher
    response = supabase.table("teachers").select(
        "username"
    ).eq("username", username).execute()

    # If at least one matching record exists, return True
    return len(response.data) > 0


# Registers a new teacher in the database
def create_teacher(username, password, name):

    # Prepare teacher details before inserting into Supabase
    data = {
        "username": username,
        "password": hash_pass(password),  # Store hashed password, not plain text
        "name": name
    }

    # Insert the teacher record into the teachers table
    response = supabase.table("teachers").insert(data).execute()

    # Return the newly inserted teacher record
    return response.data


# Authenticates a teacher using username and password
def teacher_login(username, password):

    # Find the teacher whose username matches the entered username
    response = supabase.table("teachers").select(
        "*"
    ).eq("username", username).execute()

    # Check whether a matching teacher was found
    if response.data:

        # Get the first matching teacher record
        teacher = response.data[0]

        # Compare entered password with the stored bcrypt hash
        if check_pass(password, teacher['password']):

            # Password matches -> return teacher details
            return teacher

    # Username not found or password incorrect
    return None


# ============================================================
# STUDENT FUNCTIONS
# ============================================================

# Fetches all student records from the students table
def get_all_students():

    response = supabase.table('students').select("*").execute()

    # Return the list of student records
    return response.data


# Registers a new student along with optional face and voice embeddings
def create_student(new_name, face_embedding=None, voice_embedding=None):

    # Prepare student data for insertion
    data = {
        'name': new_name,
        'face_embedding': face_embedding,
        'voice_embedding': voice_embedding
    }

    # Insert the student record into Supabase
    response = supabase.table('students').insert(data).execute()

    return response.data


# ============================================================
# SUBJECT FUNCTIONS
# ============================================================

# Creates a new subject and associates it with a teacher
def create_subject(subject_code, name, section, teacher_id):

    # Prepare subject details
    data = {
        "subject_code": subject_code,
        "name": name,
        "section": section,
        "teacher_id": teacher_id
    }

    # Insert the subject into the subjects table
    response = supabase.table("subjects").insert(data).execute()

    return response.data


# Fetches all subjects belonging to a particular teacher
def get_teacher_subjects(teacher_id):

    # Fetch subjects along with related student counts and attendance timestamps
    # subject_students(count) -> counts the enrolled students
    # attendance(timestamp) -> fetches attendance timestamps for each subject
    response = supabase.table('subjects').select(
        "*, subject_students(count), attendance(timestamp)"
    ).eq("teacher_id", teacher_id).execute()

    # Store the fetched subject records
    subjects = response.data

    # Process each subject individually
    for sub in subjects:

        # ----------------------------------------------------
        # Calculate total enrolled students
        # ----------------------------------------------------

        # Get the count from the related subject_students records
        # If no students are enrolled, use 0
        sub['total_students'] = (
            sub.get("subject_students", [{}])[0].get('count', 0)
            if sub.get('subject_students')
            else 0
        )

        # ----------------------------------------------------
        # Calculate total classes conducted
        # ----------------------------------------------------

        # Get all attendance records associated with this subject
        attendance = sub.get('attendance', [])

        # Extract timestamps and use set() to remove duplicates
        # Each unique timestamp represents one attendance session
        unique_sessions = len(set(
            log['timestamp'] for log in attendance
            if log.get('timestamp')
        ))

        # Store the total number of unique attendance sessions
        sub['total_classes'] = unique_sessions

        # ----------------------------------------------------
        # Clean the subject dictionary
        # ----------------------------------------------------

        # Remove nested relationship data because we only need
        # the calculated statistics in the frontend
        sub.pop('subject_students', None)
        sub.pop('attendance', None)

    # Return processed subject records with calculated statistics
    return subjects


# Enrolls a student into a particular subject
def enroll_student_to_subject(student_id, subject_id):

    # Prepare the student-subject relationship
    data = {
        'student_id': student_id,
        'subject_id': subject_id
    }

    # Insert the relationship into the junction table
    # subject_students connects students and subjects
    response = supabase.table('subject_students').insert(data).execute()

    return response.data


# Removes a student's enrollment from a particular subject
def unenroll_student_to_subject(student_id, subject_id):

    # Find the enrollment matching BOTH student_id and subject_id
    # Delete only that specific relationship
    response = supabase.table('subject_students').delete().eq(
        'student_id', student_id
    ).eq(
        'subject_id', subject_id
    ).execute()

    return response.data


# Fetches all subjects in which a particular student is enrolled
def get_student_subjects(student_id):

    # Fetch enrollment records along with their related subject details
    # subjects(*) retrieves all columns from the related subjects table
    response = supabase.table('subject_students').select(
        '*, subjects(*)'
    ).eq('student_id', student_id).execute()

    return response.data


# ============================================================
# ATTENDANCE FUNCTIONS
# ============================================================

# Fetches all attendance records belonging to a particular student
def get_student_attendance(student_id):

    # Fetch attendance records along with their related subject details
    response = supabase.table('attendance').select(
        '*, subjects(*)'
    ).eq('student_id', student_id).execute()

    return response.data


# Inserts one or multiple attendance records into the database
def create_attendance(logs):

    # logs can contain attendance data for multiple students
    response = supabase.table('attendance').insert(logs).execute()

    return response.data


# Fetches attendance records for all subjects owned by a particular teacher
def get_attendance_for_teacher(teacher_id):

    # Fetch attendance records and require a matching subject relationship
    # subjects!inner(*) performs an inner join with the subjects table

    response = supabase.table('attendance').select(
        "*, subjects!inner(*), students(*)"
    ).eq('subjects.teacher_id', teacher_id).execute()

    # Return attendance records with their associated subject information
    return response.data