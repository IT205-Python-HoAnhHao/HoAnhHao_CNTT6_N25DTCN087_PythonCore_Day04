def validate_registration_input(name, email, phone):
    name = name.strip()
    email = email.strip().lower()
    phone = phone.strip()


    if "@" not in email:
        return f"{name} | Email: {email} | SĐT: {phone} -> Trạng thái: KHÔNG HỢP LỆ (Thiếu '@')"

    if not phone.isdigit() or len(phone) != 10:
        return f"{name} | Email: {email} | SĐT: {phone} -> Trạng thái: KHÔNG HỢP LỆ (SĐT không hợp lệ)"

    valid_prefixes = ["03", "05", "07", "08", "09"]
    if not any(phone.startswith(prefix) for prefix in valid_prefixes):
        return f"{name} | Email: {email} | SĐT: {phone} -> Trạng thái: KHÔNG HỢP LỆ (Sai đầu số VN)"


    return f"{name} | Email: {email} | SĐT: {phone} -> Trạng thái: HỢP LỆ"



raw_registers = [
    {"name": "  Nguyen Van An  ", "email": "an.nguyen@gmail.com", "phone": "0987654321"},
    {"name": "Tran Thi Bich", "email": "bich_gmail.com", "phone": "0912345678"},
    {"name": "Le Hoang Cuong", "email": "cuong@rikkei.edu.vn", "phone": "0123456789"},
    {"name": "  Pham Minh Dung ", "email": "dung@gmail.com  ", "phone": "0355667788"}
]



for i, reg in enumerate(raw_registers, start=1):
    print(f"[{i}]" + validate_registration_input(reg["name"], reg["email"], reg["phone"]))