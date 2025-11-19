INSERT INTO users (username, email, password) VALUES
('testuser', 'test@example.com', 'hashed_password');

INSERT INTO products (name, price) VALUES
('Product 1', 29.99),
('Product 2', 49.99);

INSERT INTO orders (user_id, product_id) VALUES
(1, 1);