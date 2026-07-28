const express = require('express');
const mysql = require('mysql2/promise');
const cors = require('cors');
const bodyParser = require('body-parser');
const bcrypt = require('bcryptjs');

const app = express();

app.use(cors());
app.use(express.json());
app.use(bodyParser.json());

let pool;

// Initialize database and tables
const initializeDatabase = async () => {
  try {

    // Step 1: Connect without selecting a database
    const connection = await mysql.createConnection({
      host: '127.0.0.1',
      user: 'root',
      password: '',
      port: 3306
    });

    console.log("✅ Connected to MySQL");

    // Step 2: Create database if not exists
    await connection.query(
      `CREATE DATABASE IF NOT EXISTS voice_change`
    );

    console.log("✅ Database verified");

    await connection.end();

    // Step 3: Create pool using created database
    pool = mysql.createPool({
      host: '127.0.0.1',
      user: 'root',
      password: '',
      database: 'voice_change',
      port: 3306,
      waitForConnections: true,
      connectionLimit: 10
    });

    // Step 4: Create users table
    await pool.query(`
      CREATE TABLE IF NOT EXISTS users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(50) NOT NULL,
        email VARCHAR(100) UNIQUE NOT NULL,
        password VARCHAR(255) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
      )
    `);

    console.log("✅ Users table verified");

  } catch(err) {
    console.log("❌ Database setup failed:");
    console.log(err);
  }
};

initializeDatabase();


// ================= Register =================

app.post('/register', async (req,res)=>{

    const {username,email,password}=req.body;

    if(!username || !email || !password){
        return res.status(400).json({
            success:false,
            message:"All fields required"
        });
    }

    try{

        const [existing]=await pool.query(
            'SELECT * FROM users WHERE email=?',
            [email]
        );

        if(existing.length>0){
            return res.status(409).json({
                success:false,
                message:"User already exists"
            });
        }

        const hashedPassword=
        await bcrypt.hash(password,10);

        await pool.query(
            'INSERT INTO users(username,email,password) VALUES(?,?,?)',
            [username,email,hashedPassword]
        );

        res.json({
            success:true,
            message:"Registration successful"
        });

    } catch(err){

        console.log(err);

        res.status(500).json({
            success:false,
            message:"Registration failed"
        });

    }
});


// ================= Login =================

app.post('/login', async(req,res)=>{

    const {email,password}=req.body;

    try{

        const [result]=await pool.query(
            'SELECT * FROM users WHERE email=?',
            [email]
        );

        if(result.length===0){
            return res.status(401).json({
                success:false,
                message:"User not found"
            });
        }

        const user=result[0];

        const match=
        await bcrypt.compare(
            password,
            user.password
        );

        if(!match){
            return res.status(401).json({
                success:false,
                message:"Incorrect password"
            });
        }

        res.json({
            success:true,
            message:"Login successful",
            user:{
                id:user.id,
                username:user.username,
                email:user.email
            }
        });

    } catch(err){

        console.log(err);

        res.status(500).json({
            success:false,
            message:"Login failed"
        });
    }
});

const PORT=3001;

app.listen(PORT,()=>{
    console.log(`🚀 Server running on http://localhost:${PORT}`);
});