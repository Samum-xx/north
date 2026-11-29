CREATE TABLE IF NOT EXISTS employees (
    employee_id serial PRIMARY KEY,
    first_name  varchar(50),
    last_name   varchar(50),
    title       varchar(100),
    birth_date  date,
    notes       text
);

CREATE TABLE IF NOT EXISTS customers (
    customer_id  varchar(10) PRIMARY KEY,
    company_name varchar(80) NOT NULL,
    contact_name varchar(50),
    city         varchar(50),
    country      varchar(50),
    phone        varchar(30)
);

CREATE TABLE IF NOT EXISTS orders (
    order_id     serial PRIMARY KEY,
    customer_id  varchar(10) REFERENCES customers(customer_id),
    employee_id  int REFERENCES employees(employee_id),
    order_date   date,
    ship_city    varchar(50),
    ship_country varchar(50)
);
