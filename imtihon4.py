 # create table if not exists users(
# user_id serial primary key,
# full_name varchar(100),
# email varchar(100),
# password text,
# created_at timestamp
# );
#
# create table if not exists books(
# book_id serial primary key,
# title varchar(150),
# author_id integer references authors(author_id),
# description text,
# published_year integer,
# genre_id integer references genres(genre_id),
# created_at timestamp
# );
#
# create table if not exists authors(
# author_id serial primary key,
# full_name varchar(100),
# country varchar(100)
# );
#
# create table if not exists genres(
# genre_id serial primary key,
# name varchar(50)
# );
#
# create table if not exists comments(
# comment_id serial primary key,
# user_id integer references users(user_id),
# book_id integer references books(book_id),
# content text,
# created_at timestamp
# );
#
# -- alter table books
# -- add constraint fk_books_authors
# -- foreign key (author_id)
# -- references authors(author_id)
#
# -- alter table comments
# -- add constraint fk_comments_users
# -- foreign key (user_id)
# -- references users(user_id)
#
# -- alter table comments
# -- add constraint fk_comments_books
# -- foreign key (book_id)
# -- references books(book_id)
#
# -- alter table books
# -- add constraint fk_books_genres
# -- foreign key (genre_id)
# -- references genres(genre_id)
#
# -- insert into users(full_name,email,password,created_at)
# -- values
# -- ('Alimov Vali','alimovvali@gmail.com','111','2026-01-01'),
# -- ('Abdullayeva Dilafruz','abdullayevadilafruz@gmail.com','222','2026-02-02'),
# -- ('Omonboyeva Nargiza','omonboyevanargiza@gmail.com','333','2026-03-03')
#
# -- insert into books(title,author_id,description,published_year,genre_id,created_at)
# -- values
# -- ('book1',1,'book1 malumoti',2026,1,'2026-08-01'),
# -- ('book2',2,'book2 malumoti',2029,2,'2026-08-02'),
# -- ('book3',3,'book3 malumoti',2021,3,'2026-08-03')
#
# insert into authors(author_id,full_name,country)
# values
# (1,'author_Name1','Amerika')
# (2,'author_Name2','London')
# (3,'author_Name3','Braziliya')
#
# -- insert into genres(genre_id,name)
# -- values
# -- (1,'Dasturlash1')
# -- (2,'ilmiy')
# -- (3,'Dasturlash3')
#
# -- insert into comments(comment_id,user_id,book_id,content,created_at)
# -- values
# -- (1,1,1,'izoh1')
# -- (2,2,2,'izoh2')
# -- (3,3,3,'izoh3')
#
# -- a=variant
#
# -- 1misol
# -- select published_year from books
# -- order by published_year
#
#  -- 2. Har bir janr bo‘yicha nechta kitob borligini chiqaring
#  -- select name, count(books.genre_id) from genres
# -- inner join books on books.genre_id = genres.genre_id
#  -- group by books.genre_id, name;
#
#  -- 3. .Comment yozilmagan kitoblarni chiqaring
#  -- select books.title from books
#  -- inner join comments on comments.book_id=books.book_id
#  -- where comments.book_id is null

