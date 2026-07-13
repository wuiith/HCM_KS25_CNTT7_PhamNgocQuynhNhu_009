from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from models import CustomersList
from schemas import InputCustomer

def error_not_found():
    return {
            'statusCode': status.HTTP_404_NOT_FOUND,
            'error': 'Not Found',
            'message': 'Không tìm thấy khách hàng'
        }

#1
def test_server(db: Session):
    return {
        'statusCode': status.HTTP_200_OK,        
        'message': 'API đang chạy',
        'data' : None
    }

#2
def get_customer(db: Session):
    get_all = db.query(CustomersList).all()

    if not get_all:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='Danh sách khách hàng hiện đang trống')
    
    return {
        'statusCode': status.HTTP_201_CREATED,
        'error': None,
        'message': 'Lấy danh sách khách hàng thành công',
        'data': get_all
    }

#3
def search_customer(customer_type: str,db: Session):
    find = db.query(CustomersList).filter(CustomersList.customer_type == customer_type).all()

    if not find:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Không có cách hàng nào thuộc nhóm {customer_type}')
    
    return {
        'statusCode': status.HTTP_200_OK,
        'error': None,
        'message': 'Lấy danh sách khách hàng thành công',
        'data': find
    }

#4
def get_cus_detail(customer_id: int ,db:Session):
    get_customer = db.query(CustomersList).filter(CustomersList.id == customer_id).first()

    if not get_customer:
        return error_not_found()
    
    return {
        'statusCode': status.HTTP_200_OK,
        'error': None,
        'message': 'Lấy danh sách khách hàng thành công',
        'data': get_customer
    }

#5
def add_customer(user: InputCustomer,db: Session):
    try:
        new_customer = CustomersList(
            full_name = user.full_name,
            email = user.email,
            phone_number = user.phone_number,
            customer_type = user.customer_type
        )

        db.add(new_customer)
        db.commit()
        db.refresh(new_customer)

        return {
        'statusCode': status.HTTP_201_CREATED,
        'error': None,
        'message': 'Thêm khách hàng thành công',
        'data': new_customer
    }
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=f'Đã có lỗi xảy ra khi thêm {str(e)}')
    
#6
def update_cus(customer_id: int, user: InputCustomer, db: Session):
    update = db.query(CustomersList).filter(CustomersList.id == customer_id).first()

    if not update:
        return error_not_found()

    update.full_name = user.full_name,
    update.email = user.email,
    update.phone_number = user.phone_number,
    update.customer_type = user.customer_type

    db.commit()
    db.refresh(update)

    return {
        'statusCode': status.HTTP_200_OK,
        'error': None,
        'message': 'Cập nhật thông tin khách hàng thành công',
        'data': update
    }

#7
def delete_customer(customer_id: int, db: Session):
    find_id = db.query(CustomersList).filter(CustomersList.id == customer_id). first()

    if not find_id:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'Không tìm thấy khách hàng có id là {customer_id}')
    
    db.delete(find_id)
    db.commit()

    return {
        'statusCode': status.HTTP_200_OK,
        'error': None,
        'message': 'Xóa khách hàng thành công',
        'data': find_id
    }








