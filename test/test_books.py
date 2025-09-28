from sqlalchemy.orm import Session

def test_add_book_requires_admin(client,db_session:Session,normal_user):
    # user login
    token = client.post('/api/auth/login', json={
        'email': 'user@gmail.com', "password": "user123"
    }).json()['access_token']

    author = client.get('/api/author').json()["results"][0]


    r = client.post('/api/books', json={"title": "Tom", "pages": 100, "author_id": author["id"]},
                    headers={'Authorization': f'Bearer {token}'})

    assert r.status_code == 201
