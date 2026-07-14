# nike-k8s

build a nike shoes only full stack application for learning devops.

- frontend: react, shadcn ui, dark mode.
- backend: python, fastapi, uv
- database: postgresql

we are doing a cool frontend and backend microservice api for learning devops.

api microservices:
- api-proxy-service
- auth-service (Register, Login, JWT Authentication, Refresh Tokens)
- products-service (Import Nike product catalog, Search products, Product details, Categories, Featured products)
- user-service (User profile, Shipping information, Favorites)
- cart-service(Add to cart, Remove from cart, Update quantity, View cart)

the api-proxy-service is a custom api which is fetched from nike api. 
nike url: https://www.nike.in/men/men-s-shoes/c/92564?root=nav_3&ptype=listing%2Cmen%2Cshoes%2C1%2Call-shoes
nike api: https://www.nike.in/rest/appapi/V2/categories/products?PageSize=36&filter_format=v2&apiVersion=6&currency=INR&country_code=IN&deviceType=WEBSITE&sort=popularity&device_os=desktop&categoryId=92564&currentPage=1

sample nike api response json nike-api-res.json

the nike api fetches dumps of json, which we will read and only rearward necessary api json for the frontend ui to display. so kinda api proxy of our own.

the devops activity will be done by me later.


https://www.nike.in/rest/appapi/V2/categories/products?filter_format=v2&apiVersion=6&currency=INR&country_code=IN&sort=popularity&categoryId=92564&currentPage=1