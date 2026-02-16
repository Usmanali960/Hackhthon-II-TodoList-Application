/**
 * Check existing users in the database
 */

const { Pool } = require('pg');
const path = require('path');

// Load environment variables
require('dotenv').config({ path: path.join(__dirname, '..', '.env.local') });

async function checkUsers() {
  const pool = new Pool({
    connectionString: process.env.DATABASE_URL,
    ssl: {
      rejectUnauthorized: false
    }
  });

  try {
    console.log('🔍 Checking existing users...\n');

    // Check users
    const users = await pool.query('SELECT id, email, "emailVerified", "createdAt" FROM "user" ORDER BY "createdAt" DESC');
    console.log(`📊 Total users: ${users.rows.length}\n`);

    if (users.rows.length > 0) {
      console.log('Users in database:');
      users.rows.forEach((user, index) => {
        console.log(`  ${index + 1}. ${user.email}`);
        console.log(`     ID: ${user.id}`);
        console.log(`     Email Verified: ${user.emailVerified}`);
        console.log(`     Created: ${user.createdAt}`);
        console.log('');
      });
    } else {
      console.log('✓ No users in database yet - ready for first signup!');
    }

    // Check accounts (for email/password)
    const accounts = await pool.query('SELECT "userId", "providerId", "createdAt" FROM "account" ORDER BY "createdAt" DESC');
    console.log(`\n📊 Total accounts: ${accounts.rows.length}`);

    if (accounts.rows.length > 0) {
      console.log('\nAccounts in database:');
      accounts.rows.forEach((account, index) => {
        console.log(`  ${index + 1}. Provider: ${account.providerId}`);
        console.log(`     User ID: ${account.userId}`);
        console.log(`     Created: ${account.createdAt}`);
        console.log('');
      });
    }

  } catch (error) {
    console.error('❌ Error:', error.message);
  } finally {
    await pool.end();
  }
}

checkUsers();
