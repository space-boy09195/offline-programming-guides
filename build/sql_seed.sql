-- Sample database na ginagamit ng mga example sa guide na ito
CREATE TABLE courses (
    id    INTEGER PRIMARY KEY,
    code  VARCHAR(10) UNIQUE NOT NULL,
    title VARCHAR(100)
);
CREATE TABLE students (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    name       VARCHAR(100) NOT NULL,
    email      VARCHAR(150) UNIQUE,
    course     VARCHAR(20) DEFAULT 'BSIT',
    course_id  INTEGER REFERENCES courses(id),
    gpa        DECIMAL(3,2),
    birthday   DATE,
    phone      VARCHAR(15),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE subjects (
    id    INTEGER PRIMARY KEY,
    code  VARCHAR(20) NOT NULL,
    units INTEGER DEFAULT 3
);
CREATE TABLE enrollments (
    student_id INTEGER REFERENCES students(id),
    subject_id INTEGER REFERENCES subjects(id),
    grade      DECIMAL(3,2),
    PRIMARY KEY (student_id, subject_id)
);
CREATE TABLE accounts (
    id      INTEGER PRIMARY KEY,
    owner   VARCHAR(100),
    balance DECIMAL(10,2)
);

INSERT INTO courses (id, code, title) VALUES
    (1, 'BSIT', 'BS Information Technology'),
    (2, 'BSCS', 'BS Computer Science'),
    (3, 'BSIS', 'BS Information Systems');

INSERT INTO students (name, email, course, course_id, gpa, birthday, phone) VALUES
    ('Ana Santos',  'ana@mail.com', 'BSIT', 1, 1.50, '2005-03-14', '09171234567'),
    ('Ben Reyes',   'ben@mail.com', 'BSCS', 2, 2.25, '2004-11-02', NULL),
    ('Cy Garcia',   'cy@mail.com',  'BSIT', 1, 1.75, '2005-07-21', '09181112222'),
    ('Di Mendoza',  'di@mail.com',  'BSIS', 3, 2.00, '2004-01-30', NULL),
    ('Eli Cruz',    'eli@gmail.com','BSIT', NULL, 3.25, '2005-09-09', '09199998888');

INSERT INTO subjects (id, code, units) VALUES
    (1, 'Math 101', 3), (2, 'Prog 1', 3), (3, 'Web Dev', 3);

INSERT INTO enrollments (student_id, subject_id, grade) VALUES
    (1, 1, 1.25), (1, 2, 1.50), (2, 1, 2.50), (3, 2, 1.75), (3, 3, 2.00), (4, 1, 2.00);

INSERT INTO accounts (id, owner, balance) VALUES (1, 'Ana', 1000), (2, 'Ben', 500);
