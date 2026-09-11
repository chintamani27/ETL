CREATE TABLE orders (
    order_id VARCHAR(10) PRIMARY KEY,
    customer_id VARCHAR(10),
    product_id VARCHAR(10),
    quantity INTEGER,
    order_date DATE,
    order_status VARCHAR(20)
);

INSERT INTO orders
(
    order_id,
    customer_id,
    product_id,
    quantity,
    order_date,
    order_status
)
VALUES
('O1001', 'C101', 'P101', 1, '2026-07-01', 'Completed'),
('O1002', 'C102', 'P102', 2, '2026-07-01', 'Completed'),
('O1003', 'C103', 'P103', 1, '2026-07-02', 'Completed'),
('O1004', 'C101', 'P104', 2, '2026-07-03', 'Completed'),
('O1005', 'C105', 'P101', 1, '2026-07-03', 'Cancelled'),
('O1006', 'C106', 'P106', 2, '2026-07-04', 'Completed'),
('O1007', 'C107', 'P105', 1, '2026-07-05', 'Completed'),
('O1008', 'C108', 'P102', 3, '2026-07-05', 'Completed'),
('O1009', 'C102', 'P106', 1, '2026-07-06', 'Completed'),
('O1010', 'C103', 'P104', 2, '2026-07-06', 'Completed');