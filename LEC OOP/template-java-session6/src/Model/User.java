package Model;

public class User {
	public int id; 
	public String name; 
	public String email; 
	public String username; 
	
	public User(int i,String n, String e, String u) {
		id=i; 
		name = n; 
		email = e; 
		username = u; 
	}
	 public int getId() {
	        return id;
	    }

	 public String getName() {
	        return name;
	    }

	 public String getUsername() {
	        return username;
	    }

	 public String getEmail() {
	        return email;
	    }

	 public void setId(int id) {
	        this.id = id;
	    }

	 public void setName(String name) {
	        this.name = name;
	    }

	 public void setUsername(String username) {
	        this.username = username;
	    }

	public void setEmail(String email) {
	        this.email = email;
	    }

}
