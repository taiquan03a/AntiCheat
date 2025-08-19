const { PrismaClient } = require('@prisma/client');
const bcrypt = require('bcryptjs');

const prisma = new PrismaClient();

async function createAdminUser() {
  try {
    const adminUsername = 'admin';
    const adminPassword = 'Admin123!'; // Thay đổi password này
    
    // Hash password
    const hashedPassword = await bcrypt.hash(adminPassword, 12);
    
    // Check if admin already exists
    const existingAdmin = await prisma.user.findUnique({
      where: { username: adminUsername }
    });
    
    if (existingAdmin) {
      console.log('Admin user already exists!');
      return;
    }
    
    // Create admin user
    const admin = await prisma.user.create({
      data: {
        username: adminUsername,
        password: hashedPassword
      }
    });
    
    console.log('Admin user created successfully!');
    console.log('Username:', adminUsername);
    console.log('Password:', adminPassword);
    console.log('User ID:', admin.id);
    
  } catch (error) {
    console.error('Error creating admin user:', error);
  } finally {
    await prisma.$disconnect();
  }
}

createAdminUser();
