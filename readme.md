## Env variables

Set these before starting the service (Git Bash or Linux). Replace the placeholders with your own values.

```bash
export DATABASE_URL="mysql+pymysql://DB_USER:DB_PASSWORD@localhost:3306/helpdesk_dev"
export SMTP_HOST=smtp.gmail.com
export SMTP_PORT=587
export SMTP_USER=your_email@example.com
export SMTP_PASSWORD=your_smtp_app_password
export AUTH_SERVICE_URL=http://localhost:8081
export TICKET_SERVICE_URL=http://localhost:8082
```

A special character in the database password must be URL-encoded in `DATABASE_URL` (for example `@` becomes `%40`).

The service creates its tables (`notifications`, `notification_log`) at startup if they don't exist. The database `helpdesk_dev` and its user must exist first.
