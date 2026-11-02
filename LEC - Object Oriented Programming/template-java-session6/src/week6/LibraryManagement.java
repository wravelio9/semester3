package week6;

import java.util.HashMap;
import java.util.Scanner;

import Model.Book;
import Model.Order;
import Model.User;

import Utils.BookManagement;
import Utils.DisplayData;
import Utils.OrderManagement;
import Utils.UserManagement;

public class LibraryManagement {

	public static void main(String[] args) {
		Scanner input = new Scanner(System.in);
		
		HashMap<Integer, Book> books = new HashMap<>();
		HashMap<Integer, User> users = new HashMap<>();
		HashMap<Integer, Order> orders = new HashMap<>();
		
		int option = 1;
		while (option != 0) {
			System.out.println("\n===== LIBRARY MANAGEMENT =====");
			System.out.println("1. Add Book");
			System.out.println("2. Add User");
			System.out.println("3. Add Order");
			System.out.println("4. Delete Book");
			System.out.println("5. Delete User");
			System.out.println("6. Delete Order");
			System.out.println("7. Update Book");
			System.out.println("8. Update User");
			System.out.println("9. Update Order");
			System.out.println("10. Display Books");
			System.out.println("11. Display Users");
			System.out.println("12. Display Orders");
			System.out.println("0. Exit");
			System.out.println("Pilih Menu: ");
			option = input.nextInt();
			
			switch (option) {
				case 1: // Add book
					String judul;
					int year;
					String author;
					
					input.nextLine();
					System.out.println("Judul:");
					judul = input.nextLine();
					System.out.println("\nYear Published:");
					year = input.nextInt();
					
					input.nextLine();
					System.out.println("\nAuthor:");
					author = input.nextLine();
					
					BookManagement.addBook(books, judul, year, author);
					break;
				case 2: // Add author
					input.nextLine();
					String nama;
					String username;
					String email;
					
					nama = input.nextLine();
					username = input.nextLine();
					email = input.nextLine();
					UserManagement.addUser(users, "Mfruy", "mpruy123", "mpruy@mail.com");
					break;
					
				case 3: // Add order
					input.nextLine();
					int userId = input.nextInt();
					int bookId = input.nextInt();
					
					User user = UserManagement.getUser(users, userId);
					input.nextLine();
					Book book = BookManagement.getBook(books, bookId);
					input.nextLine();
					
					OrderManagement.addOrder(orders, user, book);
					break;
					
				case 4: // Delete book
					input.nextLine();
					bookId = input.nextInt();
					BookManagement.deleteBook(books, bookId);
					input.nextLine();
					break;
					
				case 5: // Delete user	
					input.nextLine();
					userId = input.nextInt();
					UserManagement.deleteUser(users, userId);
					input.nextLine();
					break;
					
				case 6: // Delete order
					input.nextLine();
					int orderId = input.nextInt();
					OrderManagement.deleteOrder(orders, orderId);
					input.nextLine();
					break;
					
				case 7: // Update book
					bookId = input.nextInt();
					book = BookManagement.getBook(books, bookId);
					
					String t = input.nextLine();
					int yp = input.nextInt();
					String a = input.nextLine();
					
					BookManagement.setBook(books, book, t, yp, a);
					break;
					
				case 8: // Update user
					userId = input.nextInt();
					String name = input.nextLine();
					username = input.nextLine();
					email = input.nextLine();
					
					user = UserManagement.getUser(users, userId);
					
					UserManagement.setUser(users, user, name, username, email);
					
					break;
					
				case 9: // Update order
					orderId = input.nextInt();
					userId = input.nextInt();
					bookId = input.nextInt();
					
					Order order = OrderManagement.getOrder(orders, orderId);
					book = BookManagement.getBook(books, bookId);
					user = UserManagement.getUser(users, userId);
					
					OrderManagement.setOrder(orders, order, user, book);
					break;
					
				case 10: // Display books
					DisplayData.displayBooks(books);
					input.nextLine();
					break;
				case 11: // Display Users
					
					DisplayData.displayUsers(users);
					input.nextLine();
					break;
				case 12: // display order
					DisplayData.displayOrders(orders);
					input.nextLine();
					break;
				case 0:
					
				default:
					input.nextLine();
					System.out.println("Invalid input. Try again");
					input.nextLine();
					break;
			}
		}
		
		System.out.println("Thank you!");	
	}

}
