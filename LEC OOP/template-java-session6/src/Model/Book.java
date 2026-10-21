package Model;

public class Book {
	public  int id; 
	public String title; 
	public int yearPublished; 
	public String author;
	
	public Book(int id, String title, int yearPublished, String author)
	{
		this.id = id; 
		this.title = title; 
		this.yearPublished = yearPublished; 
		this.author = author; 
	}
	public int getId() {
        return id;
    }

    public String getTitle() {
        return title;
    }

    public String getAuthor() {
        return author;
    }

    public int getYearPublished() {
        return yearPublished;
    }

    public void setId(int id) {
        this.id = id;
    }

    public void setTitle(String title) {
        this.title = title;
    }

    public void setAuthor(String author) {
        this.author = author;
    }

    public void setYearPublished(int yearPublished) {
        this.yearPublished = yearPublished;
    }
}
