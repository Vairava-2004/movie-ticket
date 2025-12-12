import mysql.connector

# ------------------ CONNECT TO MYSQL ------------------
def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",      # your MySQL password
        database="movie_booking"
    )

# ------------------ ADD MOVIE ------------------
def add_movie():
    con = connect()
    cur = con.cursor()

    title = input("Enter Movie Title: ")
    genre = input("Enter Genre: ")
    show_time = input("Enter Show Time: ")
    total_seats = int(input("Total Seats: "))

    cur.execute("""
        INSERT INTO movies (title, genre, show_time, total_seats)
        VALUES (%s, %s, %s, %s)
    """, (title, genre, show_time, total_seats))

    con.commit()
    print("Movie Added Successfully!")

# ------------------ VIEW MOVIES ------------------
def view_movies():
    con = connect()
    cur = con.cursor()
    cur.execute("SELECT * FROM movies")

    movies = cur.fetchall()
    print("\n----- MOVIE LIST -----")
    for m in movies:
        print(f"ID: {m[0]} | Title: {m[1]} | Genre: {m[2]} | Time: {m[3]} | Seats: {m[4]}")

# ------------------ BOOK TICKET ------------------
def book_ticket():
    con = connect()
    cur = con.cursor()

    movie_id = int(input("Enter Movie ID to Book: "))
    name = input("Customer Name: ")
    seats = int(input("How many seats? "))

    # Check seat availability
    cur.execute("SELECT total_seats FROM movies WHERE movie_id=%s", (movie_id,))
    result = cur.fetchone()

    if result is None:
        print("Movie Not Found!")
        return

    available = result[0]

    if seats > available:
        print("Not enough seats available!")
        return

    # Store booking
    cur.execute("""
        INSERT INTO bookings (movie_id, customer_name, seats) 
        VALUES (%s, %s, %s)
    """, (movie_id, name, seats))

    # Reduce seats
    cur.execute("""
        UPDATE movies SET total_seats = total_seats - %s WHERE movie_id=%s
    """, (seats, movie_id))

    con.commit()
    print("Ticket Booked Successfully!")

# ------------------ CANCEL TICKET ------------------
def cancel_ticket():
    con = connect()
    cur = con.cursor()

    booking_id = int(input("Enter Booking ID to Cancel: "))

    # Get booking info
    cur.execute("SELECT movie_id, seats FROM bookings WHERE booking_id=%s", (booking_id,))
    data = cur.fetchone()

    if data is None:
        print("Booking Not Found!")
        return

    movie_id, seats = data

    # delete booking
    cur.execute("DELETE FROM bookings WHERE booking_id=%s", (booking_id,))

    # restore seats
    cur.execute("""
        UPDATE movies SET total_seats = total_seats + %s WHERE movie_id=%s
    """, (seats, movie_id))

    con.commit()
    print("Ticket Canceled Successfully!")

# ------------------ MENU ------------------
def main():
    while True:
        print("\n==== MOVIE TICKET BOOKING SYSTEM ====")
        print("1. Add Movie")
        print("2. View Movie List")
        print("3. Book Ticket")
        print("4. Cancel Ticket")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_movie()
        elif choice == "2":
            view_movies()
        elif choice == "3":
            book_ticket()
        elif choice == "4":
            cancel_ticket()
        elif choice == "5":
            break
        else:
            print("Invalid choice!")

main()
