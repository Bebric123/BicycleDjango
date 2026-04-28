CREATE DATABASE Bicycle
GO
USE Bicycle


ALTER TABLE Products ALTER COLUMN [min_price] DECIMAL(18, 2)
ALTER TABLE Product_type ALTER COLUMN [coeff_product] DECIMAL(18, 2)
ALTER TABLE Production_plan ALTER COLUMN [plane_qty] INT
ALTER TABLE Components ALTER COLUMN [price_unit] DECIMAL(18, 2)
ALTER TABLE Components ALTER COLUMN [qty_werehouse] INT
ALTER TABLE Components ALTER COLUMN [min_qty] INT
ALTER TABLE Components ALTER COLUMN [qty_pack] INT
ALTER TABLE Component_type ALTER COLUMN [percent_lost] DECIMAL(18, 2)
ALTER TABLE Suppliers ALTER COLUMN [rating] INT
ALTER TABLE Suppliers ALTER COLUMN [date] DATE
ALTER TABLE Suppliers ALTER COLUMN [rating] INT
ALTER TABLE Component_suppliers ALTER COLUMN [zak_price] DECIMAL(18, 2)
ALTER TABLE Component_suppliers ALTER COLUMN [ang_delivery] INT
ALTER TABLE Component_products ALTER COLUMN [qty_compl_product] DECIMAL(18, 2)


ALTER TABLE Users
ADD id INT IDENTITY(1,1) PRIMARY KEY
ALTER TABLE Roles
ADD id INT IDENTITY(1,1) PRIMARY KEY

ALTER TABLE Products
ADD id INT IDENTITY(1,1) PRIMARY KEY
ALTER TABLE Product_type
ADD id INT IDENTITY(1,1) PRIMARY KEY

ALTER TABLE Production_plan
ADD id INT IDENTITY(1,1) PRIMARY KEY

ALTER TABLE Components
ADD id INT IDENTITY(1,1) PRIMARY KEY
ALTER TABLE Component_type
ADD id INT IDENTITY(1,1) PRIMARY KEY

ALTER TABLE Suppliers
ADD id INT IDENTITY(1,1) PRIMARY KEY
ALTER TABLE Component_suppliers
ADD id INT IDENTITY(1,1) PRIMARY KEY

ALTER TABLE Component_products
ADD id INT IDENTITY(1,1) PRIMARY KEY


ALTER TABLE Users
ADD role_id INT

ALTER TABLE Products
ADD type_id INT

ALTER TABLE Production_plan
ADD product_id INT

ALTER TABLE Components
ADD type_id INT

ALTER TABLE Component_suppliers
ADD supplier_id INT
ALTER TABLE Component_suppliers
ADD compl_id INT

ALTER TABLE Component_products
ADD compl_id INT
ALTER TABLE Component_products
ADD product_id INT


UPDATE u
SET u.role_id = r.id
FROM Users u
JOIN Roles r ON u.role = r.name_role

UPDATE u
SET u.type_id = r.id
FROM Products u
JOIN Product_type r ON u.type_product = r.type_product

UPDATE u
SET u.product_id = r.id
FROM Production_plan u
JOIN Products r ON u.name_product = r.name_product

UPDATE u
SET u.type_id = r.id
FROM Components u
JOIN Component_type r ON u.type_compl = r.type_compl

UPDATE u
SET u.compl_id = r.id
FROM Component_suppliers u
JOIN Components r ON u.compl = r.name_compl
UPDATE u
SET u.supplier_id = r.id
FROM Component_suppliers u
JOIN Suppliers r ON u.supplier = r.name_supplier

UPDATE u
SET u.compl_id = r.id
FROM Component_products u
JOIN Components r ON u.compl = r.name_compl
UPDATE u
SET u.compl_id = r.id
FROM Component_products u
JOIN Components r ON u.compl = r.name_compl


ALTER TABLE Users
DROP COLUMN role
ALTER TABLE Roles
DROP COLUMN Id_role

ALTER TABLE Products
DROP COLUMN type_product

ALTER TABLE Production_plan
DROP COLUMN name_product

ALTER TABLE Components
DROP COLUMN type_compl

ALTER TABLE Component_suppliers
DROP COLUMN compl
ALTER TABLE Component_suppliers
DROP COLUMN supplier

ALTER TABLE Component_products
DROP COLUMN compl
ALTER TABLE Component_products
DROP COLUMN product


ALTER TABLE Users
ADD CONSTRAINT FK_role
FOREIGN KEY (role_id) REFERENCES Roles(id)

ALTER TABLE Products
ADD CONSTRAINT FK_product_type
FOREIGN KEY (type_id) REFERENCES Product_type(id)

ALTER TABLE Production_plan
ADD CONSTRAINT FK_product_plan
FOREIGN KEY (product_id) REFERENCES Products(id)

ALTER TABLE Components
ADD CONSTRAINT FK_components_type
FOREIGN KEY (type_id) REFERENCES Component_type(id)

ALTER TABLE Component_suppliers
ADD CONSTRAINT FK_components_compl
FOREIGN KEY (compl_id) REFERENCES Components(id)
ALTER TABLE Component_suppliers
ADD CONSTRAINT FK_components_supplier
FOREIGN KEY (supplier_id) REFERENCES Suppliers(id)

ALTER TABLE Component_products
ADD CONSTRAINT FK_components_compl2
FOREIGN KEY (compl_id) REFERENCES Components(id)
ALTER TABLE Component_products
ADD CONSTRAINT FK_components_product
FOREIGN KEY (product_id) REFERENCES Products(id)

USE master 
GO
CREATE LOGIN django_user WITH PASSWORD = '123'
USE Bicycle
GO
CREATE USER django_user FOR LOGIN django_user
ALTER ROLE db_owner ADD MEMBER django_user