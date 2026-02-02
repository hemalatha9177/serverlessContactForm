# AWS Setup for Students

## Quick Setup:
1. **Teacher's version** (you): Runs locally with WAMP
2. **Student's version**: Runs on AWS with 2 steps:

### Step 1: Create AWS RDS Database
1. Go to AWS Console → RDS → Create database
2. Choose MySQL → Free tier
3. Set:
   - DB name: `serverless_db`
   - Username: `admin`
   - Password: `your_password`
4. Click Create
5. Copy the "Endpoint" (looks like: `xxx.abc123.us-east-1.rds.amazonaws.com`)

### Step 2: Create AWS SES for Email
1. Go to AWS Console → SES
2. Verify your email address
3. Create SMTP credentials
4. Copy SMTP Username and Password

### Step 3: Set Environment Variables
On your server, run:
```bash
# Database
export AWS_RDS_HOST=your-database-endpoint.amazonaws.com
export AWS_RDS_DB_NAME=serverless_db
export AWS_RDS_USER=admin
export AWS_RDS_PASSWORD=yourpassword

# Email
export AWS_SES_USER=your-smtp-username
export AWS_SES_PASS=your-smtp-password
export AWS_SES_FROM=your-verified-email@example.com