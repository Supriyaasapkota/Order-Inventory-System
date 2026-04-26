# Simple Order and Inventory System 

## Section 1 Bonus 
To handle a high volume of 10,000 orders per minute, I would redesign the system using the following approach:

1.Caching:
Instead of checking the database every time to see if stock is available, we can store the main data in a superfast “short-term memory” (like Redis). This allows the system to instantly know whether a product is in stock when a customer places an order.

2.Order Queue:
If 10,000 orders arrive at the same time, it may crash the system. So, I will create a virtual line (message queue). Orders will be placed in the queue, and the system will process them one by one. This ensures that even if the server is slow, it will not crash.

3.Load Balancing:
Instead of relying on a single server, I will use multiple servers. On top of that, I will add a traffic controller (load balancer) that distributes incoming requests evenly across all servers.

4.Database Indexing:
To find products faster, I will use indexing, which speeds up search results,similar to finding a word in a dictionary.

## Section 2 Warehouse Allocation

 ### Q1 : Allocation Plan
 Shampoo (P1): Customer needs 8 units. Warehouse A has only 5 units, but Warehouse B has 10 units. So, I will take  8 units of shampoo from Warehouse B, which can fulfill this request entirely.

Soap (P2): Customer needs 6 units. Warehouse B has only 5 units, but Warehouse A has 10 units. So, I will take 6 units of soap from Warehouse A, so it can fulfill this request entirely.

### Q2: Strategy
To fulfill this order, I use the "Minimize Shipment Splits" strategy.

Reason:

1.Lowering Shipping Cost:
If I take one product (shampoo) from both warehouses and send it in small quantities, it will require separate packaging and multiple shipments, which increases the shipping cost. If I send the product from one warehouse, the packing and courier cost will be more efficient.

2.Operational Efficiency:
In the warehouse, it will be easier for staff to pick and pack items. One warehouse will handle the full quantity of shampoo, and the other will handle the soap. This reduces confusion and helps dispatch the order faster.

### Question 3: Assumptions
While creating this allocation plan, I have made the following explicit assumptions:

1.Equal Shipping Cost: I assume that shipping from both Warehouse A and Warehouse B costs almost the same.

2.Correct Inventory: I assume the stock numbers given are accurate and the items are available for immediate shipment.

3.Similar Delivery Time: I assume both warehouses are at a similar distance from the customer, so delivery time will be almost the same.

4.Packaging Availability: I assume both warehouses have enough packaging materials to pack and send the orders.

## Section 3 Quantitative and Logical Resoning 

### Q1 Throughput Calculation 

Time per order: 2 seconds

Parallel capacity: 5 orders

Formula: (Total Seconds in 1 Minute/Time Per Order)xParallel Capacity 

Calculation:
(60second/2s)x5
=150 orders per minute

### Q2 Overload Scenario


If orders increase to 300 per minute, which is more than the system capacity (150 per minute):

Effect: Orders will start waiting in a queue, which makes the system slow (high delay).

Failure Mode: The system may run out of resources like memory or CPU, which can cause request timeout errors or even a system crash.

### Q3  Improvement Suggestion

Improvement: Use horizontal scaling by adding more servers with a load balancer.

Reason: This increases the system’s ability to handle more requests at the same time. For example, if we double the number of servers, the system can handle up to 300 orders per minute, which helps prevent overload and keeps the system running smoothly.



## How to Run the Code

1.Ensure you have Python 3 installed on your system.
2.Create a folder for the project.
3.Inside the folder, create a new file named ordersystem.py.
4.Open the terminal in that folder.
5.Run the following command:
python ordersystem.py