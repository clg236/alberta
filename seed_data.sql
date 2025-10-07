-- Instructors
INSERT INTO instructors (name, email) VALUES
('Dr. Sarah Johnson', 'sarah@university.edu'),
('Prof. Michael Chen', 'michael@university.edu');

-- Courses
INSERT INTO courses (title, code, instructor_id) VALUES
('Intro to Programming', 'CS101', 1),
('Data Structures', 'CS201', 2),
('Web Development', 'CS301', 1);

-- Students
INSERT INTO students (name, email) VALUES
('Alice Martinez', 'alice@student.edu'),
('Bob Thompson', 'bob@student.edu'),
('Carol White', 'carol@student.edu');

-- Enrollments
INSERT INTO enrollments (student_id, course_id) VALUES
(1, 1), (1, 3),  -- Alice in CS101 and CS301
(2, 1), (2, 2),  -- Bob in CS101 and CS201
(3, 2), (3, 3);  -- Carol in CS201 and CS301