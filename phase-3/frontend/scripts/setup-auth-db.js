/**
 * Better Auth Database Setup Script
 * Creates all required tables for Better Auth in Neon PostgreSQL
 */

const { Pool } = require('pg');
const fs = require('fs');
const path = require('path');

// Load environment variables
require('dotenv').config({ path: path.join(__dirname, '..', '.env.local') });

async function setupAuthDatabase() {
  // Create connection pool
  const pool = new Pool({
    connectionString: process.env.DATABASE_URL,
    ssl: {
      rejectUnauthorized: false
    }
  });

  try {
    console.log('🔗 Connecting to Neon database...');

    // Read SQL file
    const sqlPath = path.join(__dirname, 'create-auth-tables.sql');
    const sql = fs.readFileSync(sqlPath, 'utf8');

    console.log('📝 Executing SQL migration...');

    // Execute SQL
    await pool.query(sql);

    console.log('✅ Better Auth tables created successfully!');
    console.log('\nCreated tables:');
    console.log('  - user');
    console.log('  - session');
    console.log('  - account');
    console.log('  - verification');
    console.log('  - jwks');

    // Verify tables exist
    const result = await pool.query(`
      SELECT tablename
      FROM pg_tables
      WHERE schemaname = 'public'
        AND tablename IN ('user', 'session', 'account', 'verification', 'jwks')
      ORDER BY tablename;
    `);

    console.log('\n✓ Verified tables in database:');
    result.rows.forEach(row => {
      console.log(`  - ${row.tablename}`);
    });

  } catch (error) {
    console.error('❌ Error setting up database:', error.message);
    process.exit(1);
  } finally {
    await pool.end();
  }
}

// Run the setup
setupAuthDatabase();
