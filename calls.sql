CREATE TABLE calls (
    call_number INT,
    user_name VARCHAR(50),
    issue VARCHAR(20),
    status VARCHAR(10)
);

INSERT INTO calls VALUES (1, 'Ravi', 'Network', 'Open');
INSERT INTO calls VALUES (2, 'Priya', 'Login', 'Closed');
INSERT INTO calls VALUES (3, 'Ravi', 'Software', 'Open');
INSERT INTO calls VALUES (4, 'Arun', 'Hardware', 'Closed');
INSERT INTO calls VALUES (5, 'Meena', 'Login', 'Open');
INSERT INTO calls VALUES (6, 'Priya', 'Network', 'Open');

SELECT issue, COUNT(*) AS total_calls FROM calls GROUP BY issue;

SELECT * FROM calls WHERE status = 'Open';

SELECT user_name, COUNT(*) AS call_count FROM calls GROUP BY user_name HAVING COUNT(*) > 1;
