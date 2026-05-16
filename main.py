
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """

<!DOCTYPE html>
<html lang="en">

<head>

<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Radha Bihari Desi Ghee</title>

<link rel="stylesheet"
href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">

<style>

*{
    margin:0;
    padding:0;
    box-sizing:border-box;
    font-family:Arial, sans-serif;
}

body{
    background:#fdf9f2;
}

/* TOP BAR */

.topbar{
    background:#033b1f;
    color:white;
    display:flex;
    justify-content:space-between;
    padding:10px 40px;
    font-size:14px;
}

/* NAVBAR */

.navbar{
    background:white;
    display:flex;
    justify-content:space-between;
    align-items:center;
    padding:18px 50px;
    box-shadow:0 2px 10px rgba(0,0,0,0.1);
    position:sticky;
    top:0;
    z-index:1000;
}

.logo{
    display:flex;
    align-items:center;
    gap:15px;
}

.logo img{
    height:40px;
}

.logo h1{
    color:#0d4b2c;
    font-size:34px;
}

.logo span{
    color:#d4a017;
}

.nav-links a{
    text-decoration:none;
    margin:0 14px;
    color:#222;
    font-weight:bold;
}

.whatsapp-btn{
    background:#25D366;
    color:white;
    padding:14px 24px;
    border-radius:50px;
    text-decoration:none;
    font-weight:bold;
}

/* HERO */

.hero{
    min-height:100vh;
    display:flex;
    justify-content:space-between;
    align-items:center;
    gap:50px;
    padding:80px;
    flex-wrap:wrap;

    background:
    linear-gradient(rgba(0,0,0,0.45),rgba(0,0,0,0.45)),
    url('/static/hero.png');

    background-size:cover;
    background-position:center;
}

.hero-text{
    flex:1;
    min-width:320px;
}

.hero-tag{
    display:inline-block;
    background:rgba(255,255,255,0.2);
    color:white;
    padding:12px 25px;
    border-radius:40px;
    margin-bottom:20px;
}

.hero-text h1{
    font-size:70
    px;
    line-height:1.1;
    color:white;
}

.hero-text span{
    color:#f5c542;
}

.hero-text p{
    color:white;
    font-size:22px;
    line-height:1.7;
    margin-top:20px;
}

.hero-buttons{
    margin-top:35px;
}

.btn{
    padding:15px 30px;
    border-radius:50px;
    text-decoration:none;
    font-weight:bold;
    display:inline-block;
    margin-right:15px;
}

.btn-green{
    background:#0b4d2b;
    color:white;
}

.btn-gold{
    background:#d4a017;
    color:white;
}

.hero-image img{
    width:100%;
    max-width:500px;
    border-radius:30px;
    box-shadow:0 15px 30px rgba(0,0,0,0.4);
}

/* FEATURES */

.features{
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(220px,1fr));
    gap:20px;
    padding:40px 60px;
    margin-top:-40px;
}

.feature-box{
    background:white;
    padding:25px;
    border-radius:20px;
    text-align:center;
    box-shadow:0 5px 15px rgba(0,0,0,0.1);
}

.feature-box i{
    font-size:40px;
    color:#d4a017;
    margin-bottom:10px;
}

/* SECTION TITLE */

.section-title{
    text-align:center;
    font-size:50px;
    color:#0b4d2c;
    margin-top:30px;
}

/* PRODUCTS */

.products{
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(320px,1fr));
    gap:35px;
    padding:60px;
}

.product-card{
    background:white;
    border-radius:25px;
    overflow:hidden;
    box-shadow:0 5px 15px rgba(0,0,0,0.12);
    transition:0.3s;
}

.product-card:hover{
    transform:translateY(-10px);
}

.product-card img{
    width:100%;
    height:340px;
    object-fit:cover;
}

.product-content{
    padding:25px;
}

.product-content h2{
    color:#0b4d2c;
    margin-bottom:10px;
}

.price{
    color:#d4a017;
    font-size:38px;
    font-weight:bold;
    margin:15px 0;
}

/* WHY SECTION */

.why{
    background:linear-gradient(to right,#033b1f,#0d4b2c);
    margin:50px;
    border-radius:30px;
    padding:45px;
    color:white;
    text-align:center;
}

.why h1{
    margin-bottom:30px;
    font-size:46px;
}

.why-grid{
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(200px,1fr));
    gap:25px;
}

.why-box{
    background:rgba(255,255,255,0.08);
    padding:25px;
    border-radius:20px;
}

/* TESTIMONIALS */

.testimonials{
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(300px,1fr));
    gap:30px;
    padding:60px;
}

.review{
    background:white;
    padding:30px;
    border-radius:20px;
    box-shadow:0 5px 15px rgba(0,0,0,0.1);
}

/* CONTACT */

.contact{
    background:#0b4d2c;
    color:white;
    text-align:center;
    padding:70px 20px;
}

.contact h1{
    font-size:52px;
    margin-bottom:20px;
}

/* FOOTER */

.footer{
    background:black;
    color:white;
    padding:30px;
    text-align:center;
}

/* MOBILE */

@media(max-width:900px){

.topbar{
    flex-direction:column;
    text-align:center;
    gap:10px;
    padding:12px;
    font-size:13px;
}

.navbar{
    flex-direction:column;
    gap:10px;
    padding:12px;
}

.logo{
    flex-direction:column;
    text-align:center;
}

.logo h1{
    font-size:18px;
    line-height:1.2;
}

.nav-links{
    display:none;
    flex-wrap:wrap;
    justify-content:center;
    gap:15px;
}

.hero{
    flex-direction:column;
    padding:40px 20px;
    text-align:center;
    min-height:auto;
}

.hero-text{
    width:100%;
}

.hero-tag{
    font-size:14px;
    padding:10px 20px;
}

.hero-text h1{
    font-size:52px;
    line-height:1.1;
}

.hero-text p{
    font-size:20px;
    line-height:1.6;
    margin-top:20px;
}

.hero-buttons{
    display:flex;
    flex-direction:column;
    gap:15px;
    align-items:center;
}

.btn{
    width:220px;
    text-align:center;
}

.features{
    grid-template-columns:1fr;
    padding:30px 20px;
}

.products{
    grid-template-columns:1fr;
    padding:30px 20px;
}

.product-card img{
    height:280px;
}

.section-title{
    font-size:36px;
}

.why{
    margin:20px;
    padding:30px 20px;
}

.why h1{
    font-size:34px;
}

.why-grid{
    grid-template-columns:1fr;
}

.testimonials{
    grid-template-columns:1fr;
    padding:30px 20px;
}

.contact h1{
    font-size:38px;
}

}

</style>
</head>

<body>

<!-- TOP BAR -->

<div class="topbar">

<div>
★ 100% Pure &nbsp;&nbsp;
★ Bilona Method &nbsp;&nbsp;
★ Made From Curd
</div>

<div>
🚚 Free Delivery Above ₹999
</div>

</div>

<!-- NAVBAR -->

<div class="navbar">

<div class="logo">

<img src="/static/logo.png">

<h1>
RADHA BIHARI
<span>DESI GHEE</span>
</h1>

</div>

<div class="nav-links">

<a href="#">Home</a>
<a href="#products">Products</a>
<a href="#why">Benefits</a>
<a href="#reviews">Reviews</a>
<a href="#contact">Contact</a>

</div>

<a href="https://wa.me/917409922866"
class="whatsapp-btn">
WhatsApp Order
</a>

</div>

<!-- HERO -->

<section class="hero">

<div class="hero-text">

<div class="hero-tag">
THE ONLY TRUSTED BRAND
</div>

<h1>
PURE <span>DESI GHEE</span>
</h1>

<p>
Pure desi ghee made from curd using traditional<br>
Bilona method with rich aroma and authentic taste.
</p>

<div class="hero-buttons">

<a href="https://wa.me/917409922866"
class="btn btn-green">
Order Now
</a>

<a href="#products"
class="btn btn-gold">
View Products
</a>

</div>

</div>

</section>

<!-- FEATURES -->

<section class="features">

<div class="feature-box">
<i class="fa-solid fa-bowl-food"></i>
<h2>Made From Fresh Curd</h2>
</div>

<div class="feature-box">
<i class="fa-solid fa-cow"></i>
<h2>Traditional Bilona Method</h2>
</div>

<div class="feature-box">
<i class="fa-solid fa-heart"></i>
<h2>Rich Aroma & Taste</h2>
</div>

<div class="feature-box">
<i class="fa-solid fa-leaf"></i>
<h2>Pure & Chemical Free</h2>
</div>

</section>

<!-- PRODUCTS -->

<h1 class="section-title">
Our Premium Ghee
</h1>

<section class="products" id="products">

<!-- PRODUCT 1 -->

<div class="product-card">

<img src="/static/ghee500.png">

<div class="product-content">

<h2>Desi Ghee 500ml</h2>

<p>
Perfect for daily use and healthy cooking.
</p>

<div class="price">
₹599
</div>

<a href="https://wa.me/917409922866"
class="btn btn-gold">
Buy Now
</a>

</div>
</div>

<!-- PRODUCT 2 -->

<div class="product-card">

<img src="/static/ghee1l.png">

<div class="product-content">

<h2>Desi Ghee 1 Litre</h2>

<p>
Premium family pack with authentic aroma.
</p>

<div class="price">
₹1,149
</div>

<a href="https://wa.me/917409922866"
class="btn btn-gold">
Buy Now
</a>

</div>
</div>

<!-- PRODUCT 3 -->

<div class="product-card">

<img src="/static/ghee2l.png">

<div class="product-content">

<h2>Desi Ghee 2 Litre</h2>

<p>
Best value pack for large families.
</p>

<div class="price">
₹2,199
</div>

<a href="https://wa.me/917409922866"
class="btn btn-gold">
Buy Now
</a>

</div>
</div>

</section>

<!-- WHY CHOOSE -->

<section class="why" id="why">

<h1>
Why Choose Radha Bihari Desi Ghee?
</h1>

<div class="why-grid">

<div class="why-box">
<h2>100% Pure</h2>
</div>

<div class="why-box">
<h2>Made From Curd</h2>
</div>

<div class="why-box">
<h2>Bilona Method</h2>
</div>

<div class="why-box">
<h2>Improves Immunity</h2>
</div>

<div class="why-box">
<h2>Rich In Vitamins</h2>
</div>

</div>

</section>

<!-- REVIEWS -->

<h1 class="section-title">
What Our Customers Say
</h1>

<section class="testimonials" id="reviews">

<div class="review">

★★★★★ <br><br>

"The aroma and taste remind me of homemade village ghee."

<br><br>

<b>- Neha Sharma</b>

</div>

<div class="review">

★★★★★ <br><br>

"Excellent quality and premium packaging."

<br><br>

<b>- Rajesh Verma</b>

</div>

<div class="review">

★★★★★ <br><br>

"100% pure and authentic. Highly recommended!"

<br><br>

<b>- Priya Singh</b>

</div>

</section>

<!-- CONTACT -->

<section class="contact" id="contact">

<h1>Contact Us</h1>

<p><br>📞 +91 7409922866</p>

<p><br>📧 radhabiharighee@gmail.com</p>

<p><br>📍 Rampur Kalan, Budhana, Muzaffarnagar (U.P.)</p>

<br><br>

<a href="https://wa.me/917409922866"
class="btn btn-gold">
Chat on WhatsApp
</a>

</section>

<!-- FOOTER -->

<div class="footer">

<p>
© 2026 Radha Bihari Desi Ghee.
All Rights Reserved.
</p>

</div>

</body>
</html>

"""


@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)