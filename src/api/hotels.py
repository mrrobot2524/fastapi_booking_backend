from fastapi import Query, APIRouter, Body
from src.schemas.hotels import Hotel, HotelPatch
from src.api.dependencies import PaginationDep
from src.models.hotels import HotelsOrm
from src.database import async_session_maker
from sqlalchemy import insert, select,func

router = APIRouter(prefix="/hotels", tags=["Отели"])


# GET hotels
@router.get("")
async def get_hotels( 
               pagination: PaginationDep,
               location: str | None = Query(None, description="Локация"), 
               title: str | None = Query(None, description="Названия отеля"),
               ):
      per_page = pagination.per_page or 5
      async with async_session_maker() as session:
          query = select(HotelsOrm)
          if location:
              query = query.filter(func.lower(HotelsOrm.location).contains(location.strip().lower()))
          if title:
              query = query.filter(func.lower(HotelsOrm.title).contains(title.strip().lower()))
          query = (
                query
                .limit(per_page)
                .offset(per_page * (pagination.page - 1)) 
          )
              
          
          result = await session.execute(query) 
          
          hotels = result.scalars().all()
        #   print(type(hotels), hotels)
          return hotels
           
    # if pagination.page and pagination.per_page:
    #     return hotels_[pagination.per_page * (pagination.page-1):][:pagination.per_page]
        
            



# Post hotels
@router.post("")
async def create_hotels(hotel_data: Hotel = Body(openapi_examples={
    "1": {"summary": "Сочи", "value": {
        "title": "Отель Сочи 5 звезд у моря",
        "location": "ул. Моря,3",
    }},
    "2": {"summary": "Дубай", "value": {
        "title": "Отель Дубай у фонтана",
        "location": "ул. Шейха, 2",
    }},
})):
    async with async_session_maker() as session:
        add_hotel_stmt = insert(HotelsOrm).values(**hotel_data.model_dump())
        # print(add_hotel_stmt.compile(engine, compile_kwargs={"literal_binds": True}))
        await session.execute(add_hotel_stmt)
        await session.commit()
    
    return {"success": "New hotel was added"}
    
# Put hotels
@router.put("/{hotel_id}")
def edit_hotel(hotel_id: int, hotel_data: Hotel):
    global hotels
    hotel = [hotel for hotel in hotels if hotel["id"] == hotel_id][0]
    hotel["title"] = hotel_data.title
    hotel["name"] = hotel_data.name
    return {"edit": "The hotel was changed"}
    
 
 # Patch hotels
@router.patch("/{hotel_id}", summary="Частичное обновления данных об отеле", description="Тут мы частично обновляем данные об отеле: можно отправить <b>name</b>, а можно <b>title</b>")
def partialy_edit_hotel(hotel_id: int, hotel_data: HotelPatch,):
    global hotels
    hotel = [hotel for hotel in hotels if hotel["id"] == hotel_id][0]
    if hotel_data.title:
        hotel["title"] = hotel_data.title
    if hotel_data.name:
        hotel["name"] = hotel_data.name
    return {"edit": "The hotel was changed"}
    
# DELETE hotels         
@router.delete("/{hotel_id}")
def delete_hotel(hotel_id: int):
    global hotels
    hotels = [hotel for hotel in hotels if hotel["id"] != hotel_id]
    return {"status": "The hotel was deleted"}
