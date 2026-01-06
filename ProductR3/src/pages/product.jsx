import { useState } from "react";
import Navbar from "./navbar";
import "./product.css";

const Product = () => {
    const [products, setProducts] = useState([]);
    const handleSubmit = async (e) => {
        e.preventDefault();
        const search = document.getElementById("search").value;
        const productCount = document.getElementById("productCount").value;
        console.log(search, productCount);

        const response = await fetch("http://localhost:5000/rating_based", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ nbr: productCount }),
        });

        const data = await response.json();
        console.log(data);
        if (!data.rating_based_rec) {
            window.alert(data.message);
            return;
        }
        setProducts(data.rating_based_rec);
    }


    const handleRatingBased = async () => {
        const productCount = document.getElementById("productCount").value;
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


    const handleContentBased = async () => {
        const search = document.getElementById("search").value;

        const productCount = document.getElementById("productCount").value;
        const response = await fetch("http://localhost:5000/content_based", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ nbr: productCount, prod: search })
        });

        const data = await response.json();
        console.log(data);
        if (!data.content_based_rec) {
            window.alert(data.message);
            return;
        }
        setProducts(data.content_based_rec);
    }


    const handleCollaborativeFiltering = async () => {
        const productCount = document.getElementById("productCount").value;
        const response = await fetch("http://localhost:5000/collaborative_filtering", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ nbr: productCount })
        });

        const data = await response.json();
        console.log(data);
        setProducts(data.collaborative_filtering_rec);
    }


    const handleHybridRatingBased = async () => {
        const search = document.getElementById("search").value;
        const productCount = document.getElementById("productCount").value;
        const response = await fetch("http://localhost:5000/hybrid", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ nbr: productCount, prod: search })
        });

        const data = await response.json();
        console.log(data);
        setProducts(data.hybrid_rec);
    }




    return (
        <>
            <Navbar />
            <section className="types_recc">
                <div className="recs">
                    <button onClick={handleRatingBased}>Rating Based</button>
                    <button onClick={handleContentBased}>Content Based</button>
                    <button onClick={handleCollaborativeFiltering}>Collaborative Filtering</button>
                    <button onClick={handleHybridRatingBased}>Hybrid Rating Based</button>
                </div>
            </section>


            <section className="searchBar">
                <form className="searchBar-container" onSubmit={handleSubmit}>
                    <input id="search" type="text" placeholder="search" />
                    <input id="productCount" placeholder="0" type="number" />
                    <button type="submit">Search</button>
                </form>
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
        </>
    )
}

export default Product;
