import hashlib
from db_config import create_connection, execute_query

def setup_database():
    """Set up the MySQL database with all required tables"""
    connection = create_connection()
    
    if connection is None:
        print("Error: Could not connect to the MySQL database")
        return False
    
    # Create users table
    create_users_table = """
    CREATE TABLE IF NOT EXISTS users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(50) UNIQUE NOT NULL,
        email VARCHAR(100) UNIQUE NOT NULL,
        password VARCHAR(255) NOT NULL,
        user_type VARCHAR(20) NOT NULL,
        phone VARCHAR(20),
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """
    
    # Create vehicles table
    create_vehicles_table = """
    CREATE TABLE IF NOT EXISTS vehicles (
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT NOT NULL,
        plate_number VARCHAR(20) NOT NULL,
        brand VARCHAR(50) NOT NULL,
        model VARCHAR(50) NOT NULL,
        color VARCHAR(30) NOT NULL,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    );
    """
    
    # Create parkings table
    create_parkings_table = """
    CREATE TABLE IF NOT EXISTS parkings (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        address VARCHAR(255) NOT NULL,
        total_spaces INT NOT NULL,
        available_spaces INT NOT NULL,
        price_per_hour DECIMAL(10, 2) NOT NULL,
        latitude DECIMAL(10, 8),
        longitude DECIMAL(11, 8),
        manager_id INT,
        FOREIGN KEY (manager_id) REFERENCES users(id) ON DELETE SET NULL
    );
    """
    
    # Create parking_spaces table
    create_parking_spaces_table = """
    CREATE TABLE IF NOT EXISTS parking_spaces (
        id INT AUTO_INCREMENT PRIMARY KEY,
        parking_id INT NOT NULL,
        space_number VARCHAR(20) NOT NULL,
        is_occupied BOOLEAN NOT NULL DEFAULT 0,
        vehicle_type VARCHAR(30) NOT NULL,
        FOREIGN KEY (parking_id) REFERENCES parkings(id) ON DELETE CASCADE
    );
    """
    
    # Create reservations table
    create_reservations_table = """
    CREATE TABLE IF NOT EXISTS reservations (
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT NOT NULL,
        parking_id INT NOT NULL,
        space_id INT NOT NULL,
        vehicle_id INT NOT NULL,
        start_time TIMESTAMP NOT NULL,
        end_time TIMESTAMP NULL,
        status VARCHAR(20) NOT NULL,
        payment_status VARCHAR(20) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
        FOREIGN KEY (parking_id) REFERENCES parkings(id) ON DELETE CASCADE,
        FOREIGN KEY (space_id) REFERENCES parking_spaces(id) ON DELETE CASCADE,
        FOREIGN KEY (vehicle_id) REFERENCES vehicles(id) ON DELETE CASCADE
    );
    """
    
    # Create payments table
    create_payments_table = """
    CREATE TABLE IF NOT EXISTS payments (
        id INT AUTO_INCREMENT PRIMARY KEY,
        reservation_id INT NOT NULL,
        amount DECIMAL(10, 2) NOT NULL,
        payment_method VARCHAR(50) NOT NULL,
        payment_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        status VARCHAR(20) NOT NULL,
        FOREIGN KEY (reservation_id) REFERENCES reservations(id) ON DELETE CASCADE
    );
    """
    
    # Create notifications table
    create_notifications_table = """
    CREATE TABLE IF NOT EXISTS notifications (
        id INT AUTO_INCREMENT PRIMARY KEY,
        user_id INT NOT NULL,
        message TEXT NOT NULL,
        type VARCHAR(20) NOT NULL,
        is_read BOOLEAN NOT NULL DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
    );
    """
    
    # Execute all table creation queries
    tables = [
        create_users_table,
        create_vehicles_table,
        create_parkings_table,
        create_parking_spaces_table,
        create_reservations_table,
        create_payments_table,
        create_notifications_table
    ]
    
    for table in tables:
        execute_query(connection, table)
    
    # Check if admin user exists
    check_admin = "SELECT id FROM users WHERE username = 'admin'"
    cursor = execute_query(connection, check_admin)
    admin_exists = cursor.fetchone() if cursor else None
    
    # Create admin user if it doesn't exist
    if not admin_exists:
        # Hash the password
        password = "admin123"  # Default admin password
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        # Insert admin user
        create_admin = """
        INSERT INTO users (username, email, password, user_type, phone)
        VALUES (%s, %s, %s, %s, %s)
        """
        admin_data = ('admin', 'admin@securepark.com', hashed_password, 'admin', '+237600000000')
        execute_query(connection, create_admin, admin_data)
        print("Admin user created successfully")
    
    # Create sample parkings if none exist
    check_parkings = "SELECT COUNT(*) FROM parkings"
    cursor = execute_query(connection, check_parkings)
    parking_count = cursor.fetchone()[0] if cursor else 0
    
    if parking_count == 0:
        # Insert sample parkings
        sample_parkings = [
            ('Parking Central', 'Avenue de la Liberté, Yaoundé', 50, 50, 500, 3.8667, 11.5167, 1),
            ('Parking du Marché', 'Rue du Commerce, Douala', 30, 30, 300, 4.0511, 9.7679, 1),
            ('Parking de l\'Université', 'Campus Universitaire, Yaoundé', 100, 100, 200, 3.8560, 11.5013, 1)
        ]
        
        insert_parking = """
        INSERT INTO parkings (name, address, total_spaces, available_spaces, price_per_hour, latitude, longitude, manager_id)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        for parking_data in sample_parkings:
            execute_query(connection, insert_parking, parking_data)
            
            # Get the last inserted parking ID
            cursor = execute_query(connection, "SELECT LAST_INSERT_ID()")
            parking_id = cursor.fetchone()[0]
            
            # Create parking spaces for this parking
            total_spaces = parking_data[2]
            for i in range(1, total_spaces + 1):
                vehicle_type = "Standard"
                if i % 10 == 0:
                    vehicle_type = "Handicapé"
                elif i % 5 == 0:
                    vehicle_type = "Camion"
                
                space_query = """
                INSERT INTO parking_spaces (parking_id, space_number, is_occupied, vehicle_type)
                VALUES (%s, %s, %s, %s)
                """
                space_data = (parking_id, f"P{parking_id}-{i:03d}", 0, vehicle_type)
                execute_query(connection, space_query, space_data)
        
        print("Sample parkings created successfully")
    
    print("Database setup completed successfully")
    return True

if __name__ == "__main__":
    setup_database()