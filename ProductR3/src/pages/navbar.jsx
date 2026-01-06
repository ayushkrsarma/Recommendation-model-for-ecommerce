import './index.css';
import { Link } from 'react-router-dom';

const Navbar = () => {
    return (
        <>
            <section className="Navbar">
                <div className="Container">
                    <Link to="/" className='Logo'>
                        <img src="./productLogo.svg" alt="" />
                        <h3> EcommR3 </h3>
                    </Link>
                    <div className='Sidebar'>
                        <ul>
                            <Link to='/' id='DashboardLink'><li>Dashboard</li></Link>
                            <Link to='/product' id='ProductsLink'><li>Products</li></Link>
                            <li><a href="#">Users</a></li>
                            <li><a href="#">Settings</a></li>
                        </ul>
                    </div>
                </div>
            </section>
        </>
    )
}

export default Navbar;
