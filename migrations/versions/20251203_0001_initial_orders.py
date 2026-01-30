from alembic import op
import sqlalchemy as sa

revision = "20251203_0001"
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        "orders",
        sa.Column("id", sa.Integer(), primary_key=True, index=True),
        sa.Column("user_id", sa.Integer(), nullable=False, index=True),
        sa.Column("product_id", sa.Integer(), nullable=False),
        sa.Column("quantity", sa.Integer(), nullable=False),
        sa.Column("price", sa.Float(), nullable=False),
        sa.Column("status", sa.String(length=32), nullable=False, server_default="created"),
        sa.Column("created_at", sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )

def downgrade():
    op.drop_table("orders")


def validate_email(email):
    # Implement your email validation logic here
    # For example, using a regular expression
    import re
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'
    return re.match(pattern, email) is not None

def router_users(app):
    # Import the validate_email function from the utility module
    from .utility import validate_email

    @app.route('/users', methods=['POST'])
    def create_user():
        # Assume the user data is received in the request body
        user_data = request.get_json()
        email = user_data.get('email')

        if not validate_email(email):
            return jsonify({'error': 'Invalid email format'}), 400

        # Create the user in the database
        # ...

        return jsonify({'message': 'User created successfully'}), 201