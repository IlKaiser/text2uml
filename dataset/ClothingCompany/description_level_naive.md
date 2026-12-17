Our company sells clothing of all kinds, from shoes to headwear. We need an application to manage customers, products, orders, and related data. The requirements are as follows:

**Products**
- Each product has a unique name, a description, and a net price.
- Each product is manufactured by a specific company in a specific country.
- Not every product is sold in every country; it must be possible to query in which countries a product is sold.

**Countries**
- To calculate a product's gross price (which depends on the local VAT rate), each country stores its VAT rate, its currency, and a conversion rate to the euro.

**Representatives**
- Products are distributed through representatives.
- For each representative, store first name, last name, social security number, telephone number, and email address.
- Each representative is responsible for exactly one country.

**Customers**
- For each customer, store name, address, telephone number, email address, and the countries in which they resell our goods.

**Orders**
- Orders are placed by representatives on behalf of customers.
- Each order is uniquely identifiable and refers to exactly one product.
- Each order records the order quantity, the order date, and the desired delivery date.
