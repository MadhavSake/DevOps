CREATE TABLE customers (
  id serial PRIMARY KEY,
  name text NOT NULL,
  email text NOT NULL UNIQUE
);

CREATE TABLE orders (
  id serial PRIMARY KEY,
  customer_id integer NOT NULL REFERENCES customers(id),
  item text NOT NULL,
  amount numeric(10, 2) NOT NULL
);

INSERT INTO customers (name, email)
SELECT 'Customer ' || n, 'customer' || n || '@example.com'
FROM generate_series(1, 50) AS n;

INSERT INTO orders (customer_id, item, amount)
SELECT (n % 50) + 1, 'item-' || n, (n * 3.5)
FROM generate_series(1, 500) AS n;
