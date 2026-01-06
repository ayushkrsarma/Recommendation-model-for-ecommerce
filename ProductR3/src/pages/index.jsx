import { useEffect, useState } from 'react';
import './index.css'
import Navbar from './navbar';
const Index = () => {
    const [products, setProducts] = useState([]);


    const handleRatingBased = async () => {
        const productCount = 8;
        const response = await fetch("http://localhost:5000/rating_based", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ nbr: productCount })
        });

        const data = await response.json();
        console.log(data);
        setProducts(data.rating_based_rec);
    }

    useEffect(() => {
        handleRatingBased();
    }, []);

    return (
        <>
            <Navbar />
            <section className='Hero'>
                <div className='Hero-Container'>
                    <video src="./v.mp4" autoPlay loop muted></video>
                </div>
            </section>


            <section className="products">
                {products.map((product, i) => (
                    <div key={`${i}`} className="product">
                        <img src={product['ImageURL']} alt={product['Name']} />
                        <h2>{product['Name']}</h2>
                        <p><span>Review:</span> {product['ReviewCount']}</p>
                        <p><span>Rating:</span> {product['Rating']}</p>
                    </div>
                ))}
            </section>

            <section className='Footer'>
                <div className='Footer-Container'>
                    <div className='footer-b1'>
                        <h1>About Us</h1>
                        <p>This is website for the Product recommendation system <br />
                            for e-commerce using the Artificial Intelligence.</p>
                    </div>
                    <div className='footer-b2'>
                        <h1>Quick Links</h1>
                        <ul>
                            <li><a href="#">Home</a></li>
                            <li><a href="#">Products</a></li>
                            <li><a href="#">Users</a></li>
                            <li><a href="#">Settings</a></li>
                        </ul>
                    </div>
                    <div className='footer-b3'>
                        <h1>Support</h1>
                        <ul>
                            <li><a href="#">FAQ</a></li>
                            <li><a href="#">Term and Services</a></li>
                            <li><a href="#">Privacy Policy</a></li>
                        </ul>
                    </div>
                </div>
            </section>

            <section className='Ex-footer'>
                <div className='Ex-footer-Container'>
                    <p>© 2025 All rights reserved | made in Bharat by <span>Equibre</span></p>
                </div>
            </section>
        </>
    )
}

export default Index;