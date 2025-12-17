# -- select ship_country, avg(zakaz_soni)
# -- from (select ship_country, count (*) as zakaz_soni from orders
# -- group by ship_country, customer_id) x
# -- group by ship_country;
#
# -- select customer_id, count(*) as zakaz_soni from orders
# -- where ship_country = 'usa' group by customer_id;
#
# -- select ship_country, count(*) as kechikkan from orders where shipped_date > required_date
# -- group by ship_country
#
# -- SELECT o.employee_id,
# --        EXTRACT(YEAR FROM o.order_date) AS yil,
# --        COUNT(*) AS zakazlar_soni
# -- FROM orders o
# -- WHERE o.ship_country = 'USA'
# -- GROUP BY o.employee_id, EXTRACT(YEAR FROM o.order_date)
# -- ORDER BY o.employee_id, yil;
#
# -- select extract(year from o.order_date) as yil,
# -- count(*) as zakazlar_soni
# -- from orders o, order_details od, products p
# -- where o.order_id = od.order_id
# -- and p.unit_price = (select min(unit_price) from products)
# -- group by yil
# -- order by yil;
#
# -- SELECT s.supplier_id,
# --        EXTRACT(YEAR FROM o.order_date) AS yil,
# --        COUNT(DISTINCT o.order_id) AS zakazlar_soni
# -- FROM suppliers s, products p, order_details od, orders o
# -- WHERE s.supplier_id = p.supplier_id
# --   AND p.product_id = od.product_id
# --   AND od.order_id = o.order_id
# -- GROUP BY s.supplier_id, yil
# -- ORDER BY s.supplier_id, yil;

