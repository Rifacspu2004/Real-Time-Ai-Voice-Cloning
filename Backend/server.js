const express = require('express');
const mysql = require('mysql2/promise');
const cors = require('cors');
const bodyParser = require('body-parser');
const bcrypt = require('bcryptjs');


const app = express();
app.use(cors());
app.use(express.json()); 
app.use(bodyParser.json());

// Database connection
const pool = mysql.createPool({
  host: 'localhost', // Use 127.0.0.1 instead of localhost
  user: 'root',
  password: '', // XAMPP default is empty
  database: 'voice-change',
  port: 3306, // Explicitly set port
  waitForConnections: true,
  connectionLimit: 10
});

// Create tables if they don't exist
const createTables = async () => {
  const queries = [
    `CREATE TABLE IF NOT EXISTS users (
      id INT AUTO_INCREMENT PRIMARY KEY,
      username VARCHAR(50) NOT NULL,
      email VARCHAR(100) NOT NULL UNIQUE,
      password VARCHAR(255) NOT NULL,
      created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )`];

  try {
    for (const query of queries){
      await pool.query(query);
    }
    console.log('Tables created/verified');
  } catch (err) {
    console.error('Error creating tables:', err);
  }
};

createTables();

// Helper function for error handling
const handleError = (res, err) => {
  console.error(err);
  res.status(500).json({ error: err.message });
};

// User Authentication Endpoints
app.post('/register', async (req, res) => {
  const { username, email, password } = req.body;

  if (!username || !email || !password) {
    return res.status(400).json({ success: false, message: 'All fields are required' });
  }

  try {
    const [existing] = await pool.query('SELECT * FROM users WHERE email = ?', [email]);
    if (existing.length > 0) {
      return res.status(409).json({ success: false, message: 'User already exists' });
    }

    const hashedPassword = await bcrypt.hash(password, 10);
    await pool.query(
      'INSERT INTO users (username, email, password) VALUES (?, ?, ?)',
      [username, email, hashedPassword]
    );

    res.json({ success: true, message: 'User registered successfully' });
  } catch (err) {
    console.error(err);
    res.status(500).json({ success: false, message: 'Server error during registration' });
  }
});

app.post('/login', async (req, res) => {
  const { email, password } = req.body;

  try {
    const [result] = await pool.query('SELECT * FROM users WHERE email = ?', [email]);
    if (result.length === 0) {
      return res.status(401).json({ success: false, message: 'User not found' });
    }

    const user = result[0];
    const passwordMatch = await bcrypt.compare(password, user.password);

    if (!passwordMatch) {
      return res.status(401).json({ success: false, message: 'Incorrect password' });
    }

    res.json({ 
      success: true, 
      message: 'Login successful', 
      user: {
        id: user.id,
        username: user.username,
        email: user.email
      }
    });
  } catch (err) {
    console.error(err);
    res.status(500).json({ success: false, message: 'Login failed' });
  }
});



const PORT = 3001;
app.listen(PORT, () => console.log(`Server running on http://localhost:${PORT}`));