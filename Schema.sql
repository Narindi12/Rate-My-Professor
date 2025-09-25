PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS institutions (
  institution_id INTEGER PRIMARY KEY,
  name   TEXT NOT NULL,
  city   TEXT,
  state  TEXT,
  type   TEXT    -- public/private
);

CREATE TABLE IF NOT EXISTS departments (
  department_id  INTEGER PRIMARY KEY,
  institution_id INTEGER NOT NULL,
  name           TEXT NOT NULL,
  UNIQUE (institution_id, name),
  FOREIGN KEY (institution_id) REFERENCES institutions(institution_id)
);

CREATE TABLE IF NOT EXISTS professors (
  professor_id  INTEGER PRIMARY KEY,
  department_id INTEGER NOT NULL,
  name          TEXT NOT NULL,
  program_level TEXT,   -- optional: Undergrad/Grad
  UNIQUE (department_id, name),
  FOREIGN KEY (department_id) REFERENCES departments(department_id)
);
