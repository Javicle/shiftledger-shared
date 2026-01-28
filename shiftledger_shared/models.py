from datetime import date, datetime

from sqlalchemy import (
    Boolean,
    Date,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Text,
)
from sqlalchemy.dialects.postgresql import TIMESTAMP
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


# =============== СПРАВОЧНИКИ ===============


class ProductCategory(Base):
    __tablename__ = 'product_categories'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(
        String(50), unique=True, index=True
    )  # "Пиво", "Снеки", "Шашлык"
    description: Mapped[str | None] = mapped_column(Text)


class Product(Base):
    __tablename__ = 'products'

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    category_id: Mapped[int] = mapped_column(
        ForeignKey('product_categories.id')
    )
    default_price: Mapped[float] = mapped_column(
        Numeric(10, 2)
    )  # цена по умолчанию

    category: Mapped[ProductCategory] = relationship()


# =============== ПОСТАВКИ ОТ НАЧАЛЬНИКА ===============


class Supply(Base):
    __tablename__ = 'supplies'

    id: Mapped[int] = mapped_column(primary_key=True)
    supply_date: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=False), default=datetime.utcnow
    )
    supplier_name: Mapped[str] = mapped_column(
        String(100), default='Начальник'
    )  # можно расширить
    note: Mapped[str | None] = mapped_column(Text)

    items: Mapped[list[SupplyItem]] = relationship(back_populates='supply')


class SupplyItem(Base):
    __tablename__ = 'supply_items'

    id: Mapped[int] = mapped_column(primary_key=True)
    supply_id: Mapped[int] = mapped_column(ForeignKey('supplies.id'))
    product_id: Mapped[int] = mapped_column(ForeignKey('products.id'))
    quantity: Mapped[int] = mapped_column(Integer)
    price_per_unit: Mapped[float] = mapped_column(
        Numeric(10, 2)
    )  # цена, по которой привезли

    supply: Mapped[Supply] = relationship(back_populates='items')
    product: Mapped[Product] = relationship()

    @property
    def total_cost(self) -> float:
        return self.quantity * self.price_per_unit


# =============== СМЕНЫ И ОТЧЁТЫ ===============


class ShiftReport(Base):
    __tablename__ = 'shift_reports'

    id: Mapped[int] = mapped_column(primary_key=True)
    report_date: Mapped[date] = mapped_column(
        Date, default=date.today, index=True
    )
    start_time: Mapped[datetime] = mapped_column(TIMESTAMP(timezone=False))
    end_time: Mapped[datetime] = mapped_column(TIMESTAMP(timezone=False))
    is_night: Mapped[bool] = mapped_column(
        Boolean, default=False
    )  # ночь = True

    # Продажи
    sales_items: Mapped[list[SaleItem]] = relationship(back_populates='report')

    # Расчётные поля (можно хранить или считать на лету)
    total_revenue: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)
    debt_payment_made: Mapped[float] = mapped_column(
        Numeric(12, 2), default=0.0
    )  # сколько сегодня отдали

    @property
    def net_income(self) -> float:
        return self.total_revenue - self.debt_payment_made


class SaleItem(Base):
    __tablename__ = 'sale_items'

    id: Mapped[int] = mapped_column(primary_key=True)
    report_id: Mapped[int] = mapped_column(ForeignKey('shift_reports.id'))
    product_id: Mapped[int] = mapped_column(ForeignKey('products.id'))
    quantity_sold: Mapped[int] = mapped_column(Integer)
    price_sold_at: Mapped[float] = mapped_column(
        Numeric(10, 2)
    )  # цена продажи (может отличаться!)

    report: Mapped[ShiftReport] = relationship(back_populates='sales_items')
    product: Mapped[Product] = relationship()

    @property
    def revenue(self) -> float:
        return self.quantity_sold * self.price_sold_at


# =============== ДОЛГИ ===============


class DebtRecord(Base):
    __tablename__ = 'debt_records'

    id: Mapped[int] = mapped_column(primary_key=True)
    description: Mapped[str] = mapped_column(String(200))
    amount: Mapped[float] = mapped_column(Numeric(12, 2))
    created_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=False), default=datetime.now()
    )
    is_supply_related: Mapped[bool] = mapped_column(
        Boolean, default=False
    )  # True = поставка
    supply_id: Mapped[int | None] = mapped_column(
        ForeignKey('supplies.id'), nullable=True
    )


class DebtPayment(Base):
    __tablename__ = 'debt_payments'

    id: Mapped[int] = mapped_column(primary_key=True)
    amount: Mapped[float] = mapped_column(Numeric(12, 2))
    paid_at: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=False), default=datetime.now()
    )
    shift_report_id: Mapped[int | None] = mapped_column(
        ForeignKey('shift_reports.id'), nullable=True
    )
