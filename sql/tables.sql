CREATE TABLE d_customers (
    customer_id INT PRIMARY KEY,
    name VARCHAR(255),
    city VARCHAR(100),
    state VARCHAR(10),
    signup_date DATE
);

CREATE TABLE d_products (
    product_id INT PRIMARY KEY,
    product_name VARCHAR(255),
    category VARCHAR(100),
    price NUMERIC(10,2)
);

CREATE TABLE d_payments (
    payment_id INT PRIMARY KEY,
    payment_method VARCHAR(100),
    payment_status VARCHAR(50)
);

CREATE TABLE d_date (
    date_id DATE PRIMARY KEY,
    year INT,
    month INT,
    day INT,
    weekday VARCHAR(20)
);

CREATE TABLE f_sales (
    sale_id SERIAL PRIMARY KEY,

    order_id INT,

    customer_id INT,
    product_id INT,
    payment_id INT,

    order_date DATE,

    quantity INT,
    total_value NUMERIC(10,2),

    FOREIGN KEY (customer_id)
        REFERENCES d_customers(customer_id),

    FOREIGN KEY (product_id)
        REFERENCES d_products(product_id),

    FOREIGN KEY (payment_id)
        REFERENCES d_payments(payment_id),

    FOREIGN KEY (order_date)
        REFERENCES d_date(date_id)
);