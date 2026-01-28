from sqlalchemy import create_engine, Column, Integer, String, Boolean, ForeignKey, Enum, Float
from sqlalchemy.orm import declarative_base, relationship
import enum

db = create_engine("sqlite:///test.db")

Base = declarative_base()

class UserRole(enum.Enum):
    ADMIN = "admin"
    USER = "user"


class User(Base):
    __tablename__ = "users"

    id = Column("id", Integer, primary_key=True, autoincrement=True, nullable=False, unique=True, )
    name = Column("name", String, nullable=False)
    email = Column("email", String, nullable=False, unique=True)
    password = Column("password", String, nullable=False)
    active = Column("active", Boolean, default=True)
    role = Column("role", Enum(UserRole), default=UserRole.USER , nullable=False)

    def __init__(self, name: str, email: str, password: str):
        self.name = name
        self.email = email
        self.password = password

class ItemSize(enum.Enum):
    SMALL = "small"
    MEDIUM = "medium"
    LARGE = "large"

class PizzaType(enum.Enum):
    VEGETARIAN = "vegetarian"
    NON_VEGETARIAN = "non_vegetarian"
    VEGAN = "vegan"

class Item(Base):
    __tablename__ = "items"

    id = Column("id", Integer, primary_key=True, autoincrement=True, nullable=False, unique=True)
    title = Column("title", String, nullable=False)
    description = Column("description", String, nullable=True)
    size = Column("size", Enum(ItemSize), nullable=False)
    pizza_type = Column("pizza_type", Enum(PizzaType), nullable=False)
    price = Column("price", Float, nullable=False)
    owner_id = Column("owner_id", Integer, ForeignKey("users.id"), nullable=False)

    def __init__(self, title: str, description: str, size: ItemSize, pizza_type: PizzaType, price: float, owner_id: int):
        self.title = title
        self.description = description
        self.size = size
        self.pizza_type = pizza_type
        self.price = price
        self.owner_id = owner_id

class OrderStatus(enum.Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    CANCELED = "canceled"

class Order(Base):
    __tablename__ = "orders"
    id = Column("id", Integer, primary_key=True, autoincrement=True, nullable=False, unique=True)
    user_id = Column("user_id", Integer, ForeignKey("users.id"), nullable=False)
    status = Column("status", Enum(OrderStatus), default=OrderStatus.PENDING, nullable=False)
    items = relationship("OrderItem", back_populates="order")

    @property
    def total_price(self):
        return sum(oi.item.price * oi.quantity for oi in self.items)


class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column("id", Integer, primary_key=True, autoincrement=True, nullable=False, unique=True)
    order_id = Column("order_id", Integer, ForeignKey("orders.id"), nullable=False)
    item_id = Column("item_id", Integer, ForeignKey("items.id"), nullable=False)
    quantity = Column("quantity", Integer, nullable=False)
    order = relationship("Order", back_populates="items")
    item = relationship("Item")

    def __init__(self, order_id: int, item_id: int, quantity: int):
        self.order_id = order_id
        self.item_id = item_id
        self.quantity = quantity

