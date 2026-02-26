-- Active: 1761217688519@@127.0.0.1@3306@mysql
CREATE DATABASE pizza_sales_dbb;
USE pizza_sales_dbb;

-- Table for pizza types
CREATE TABLE pizza_types (
  pizza_type_id VARCHAR(20) PRIMARY KEY,
  name VARCHAR(100),
  category VARCHAR(50),
  ingredients TEXT
);

-- Table for individual pizzas
CREATE TABLE pizzas (
  pizza_id VARCHAR(20) PRIMARY KEY,
  pizza_type_id VARCHAR(20),
  size VARCHAR(10),
  price DECIMAL(6,2),
  FOREIGN KEY (pizza_type_id) REFERENCES pizza_types(pizza_type_id)
);

-- Table for orders
CREATE TABLE orders (
  order_id INT PRIMARY KEY,
  date DATE,
  time TIME
);

-- Table for order details (pizzas in each order)
CREATE TABLE order_details (
  order_details_id INT PRIMARY KEY,
  order_id INT,
  pizza_id VARCHAR(20),
  quantity INT,
  FOREIGN KEY (order_id) REFERENCES orders(order_id),
  FOREIGN KEY (pizza_id) REFERENCES pizzas(pizza_id)
);
-- select * from pizza_types;
-- select * from pizzas; 
-- select * from orders;
-- select * from order_details;




