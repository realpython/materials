CREATE TABLE users (
    username varchar(30),
    admin boolean
);

INSERT INTO users
    (username, admin)
VALUES
    ('ran', true),
    ('haki', false);
