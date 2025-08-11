from db import get_db
from db.models import Comment

"""
1. Добавление коммента
"""


def add_comment_db(user_id, post_id, text):
    db = next(get_db())

    new_comment = Comment(user_id=user_id, post_id=post_id,
                          text=text)
    db.add(new_comment)
    db.commit()
    return new_comment.id


# 2. Получение коммента по айди пользовтеля(вернет все)
def get_exact_user_comments_db(user_id):
    db = next(get_db())
    exact_user_comments = db.query(Comment).filter_by(user_id=user_id).first()
    return exact_user_comments


# 3. Получение коммента по айди поста(вернет все)
def get_exact_post_comments_db(post_id):
    db = next(get_db())
    exact_post_comments = db.query(Comment).filter_by(post_id=post_id).first()
    return exact_post_comments


# 4. Изменение коммента
def update_comment_text_db(comment_id, new_text):
    db = next(get_db())

    exact_comment = db.query(Comment).filter_by(id=comment_id).first()
    if exact_comment:
        if new_text:
            exact_comment.text = new_text
            db.commit()
            return True
    return False


# 5. Удаление коммента
def delete_comment_db(comment_id):
    db = next(get_db())

    exact_comment = db.query(Comment).filter_by(id=comment_id).first()
    if not exact_comment:
        return False
    db.delete(exact_comment)
    db.commit()
    return True

