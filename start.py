# Таблицы и настройки предоставлены курсом, реализация allocate — ваша задача.
from models import Base, EquipmentRequest, Stock  # noqa: F401
from sqlalchemy.ext.asyncio import AsyncSession


async def allocate(session: AsyncSession, *, fail=False):
    # TODO: получите склад и заявки в порядке create_date, id.
    # TODO: перенесите min(остаток, непокрытая потребность), изменив обе записи.
    # TODO: flush после шага; при fail вызовите RuntimeError после первой выдачи.
    # Commit выполняется только внешним блоком session.begin().
    raise NotImplementedError('Реализуйте распределение оборудования')
