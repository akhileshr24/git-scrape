from database.crud import (
    get_all_posts,
    get_post_by_id,
    update_post,
    delete_post
)

# READ all
posts = get_all_posts()
print("All posts:", len(posts))

# READ one
post = get_post_by_id(2)
print("Single post:", post)

# UPDATE
updated = update_post(
    3,
    3,
    "Updated Python Title",
    "Learning CRUD operations"
)
print("Updated:", updated)

# DELETE
deleted = delete_post(10)
print("Deleted:", deleted)
