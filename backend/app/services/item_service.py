from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.item import Item
from app.schemas.item import ItemCreate, ItemUpdate


class ItemService:
    @staticmethod
    def list_items(db: Session) -> list[Item]:
        return list(db.scalars(select(Item).order_by(Item.id.desc())).all())

    @staticmethod
    def create_item(db: Session, payload: ItemCreate) -> Item:
        item = Item(title=payload.title, description=payload.description)
        db.add(item)
        db.commit()
        db.refresh(item)
        return item

    @staticmethod
    def get_item(db: Session, item_id: int) -> Item | None:
        return db.get(Item, item_id)

    @staticmethod
    def update_item(db: Session, item: Item, payload: ItemUpdate) -> Item:
        if payload.title is not None:
            item.title = payload.title
        if payload.description is not None:
            item.description = payload.description
        db.add(item)
        db.commit()
        db.refresh(item)
        return item

    @staticmethod
    def delete_item(db: Session, item: Item) -> None:
        db.delete(item)
        db.commit()
