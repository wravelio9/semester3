package Model;
import java.util.HashMap;

public class Order {
	public int id; 
	public User user; 
	public HashMap<Integer, Book> books; 
	
	public Order(int id, User u) {
		this.id=id; 
		user = u; 
		books = new HashMap<>(); 
	}
	
	  public int getId() {
	        return id;
	    }

	    public User getUser() {
	        return user;
	    }

	    public HashMap<Integer, Book> getBooks() {
	        return books;
	    }

	    public void setId(int id) {
	        this.id = id;
	    }

	    public void setUser(User user) {
	        this.user = user;
	    }

	    public void setBooks(HashMap<Integer, Book> books) {
	        this.books = books;
	    }

	    public void addBook(Book book) {
	        books.put(book.getId(), book);
	    }

	    public void removeBook(int bookId) {
	        books.remove(bookId);
	    }
}
