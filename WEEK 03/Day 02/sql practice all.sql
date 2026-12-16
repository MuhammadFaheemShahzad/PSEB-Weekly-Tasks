
CREATE TABLE hostel_expenses (id INT, item VARCHAR(50), amount INT);

INSERT INTO hostel_expenses VALUES (1, 'Hostel mess', 6500);
INSERT INTO hostel_expenses VALUES (2, 'MTCL wifi', 1000);
INSERT INTO hostel_expenses VALUES (3, 'Chai', 600);

SELECT * FROM hostel_expenses WHERE amount > 800;

UPDATE hostel_expenses SET amount = 1200 WHERE item = 'MTCL wifi';

DELETE FROM hostel_expenses WHERE item = 'Chai';

SELECT * FROM hostel_expenses;