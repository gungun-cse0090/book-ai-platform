async function getBooks() {
    let search = document.getElementById("searchBox").value;

    let url = "http://127.0.0.1:8000/books/";

    if (search) {
        url += "?search=" + search;
    }

    let response = await fetch(url);
    let data = await response.json();

    let container = document.getElementById("bookList");
    container.innerHTML = "";

    if (data.length === 0) {
        container.innerHTML = "<p>No books found 😢</p>";
        return;
    }

    data.forEach(book => {
        container.innerHTML += `
            <div class="book">
                <h3>${book.title}</h3>
                <p><b>Author:</b> ${book.author}</p>
                <p><b>Rating:</b> ⭐ ${book.rating}</p>
                <p>${book.description}</p>
            </div>
        `;
    });
}