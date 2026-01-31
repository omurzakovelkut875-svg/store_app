from sqladmin import ModelView
from my_site.database.models import UserProfile, Category, SubCategory, Product, ProductImage, Review, RefreshToken



class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.id, UserProfile.first_name, UserProfile.last_name,UserProfile.username,
                   UserProfile.email, UserProfile.status, UserProfile.date_register]


class CategoryAdmin(ModelView, model=Category):
    column_list = [Category.id, Category.category_name, Category.category_image]


class SubCategoryAdmin(ModelView, model=SubCategory):
    column_list = [SubCategory.id, SubCategory.subcategory_name, SubCategory.category]


class ProductAdmin(ModelView, model=Product):
    column_list = [Product.id, Product.product_name, Product.price, Product.article, Product.subcategory, Product.created_date]


class ProductImageAdmin(ModelView, model=ProductImage):
    column_list = [ProductImage.id, ProductImage.product, ProductImage.image]


class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.id, Review.user, Review.products, Review.rating, Review.text, Review.created_date]


class RefreshTokenAdmin(ModelView, model=RefreshToken):
    column_list = [RefreshToken.id, RefreshToken.user_token, RefreshToken.token, RefreshToken.created_date]



