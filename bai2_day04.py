def safe_process_invoice(order_id, raw_total, discount_code, is_vip):
    try:
        # Ép kiếu số:
        total = float(raw_total)

        # Tính chiết khấu vip:
        discount = 0
        if discount_code == "VIP10":
            discount = total * 0.10
        elif discount_code == "VIP20":
            discount = total * 0.20


        # tổng sau chiết khấu:
        after_discount = total - discount

        # thuế vat 10%
        vat = after_discount * 0.10

        # Tổng cuối cùng:
        final_total = after_discount + vat

        # Phân loại hóa đơn
        if is_vip and total >= 10_000_000:
            category = "HÓA ĐƠN LỚN (VIP)"
        else:
            category = "HÓA ĐƠN THƯỜNG"

        if discount > 0:
            print(f"[{order_id}] Tiền hàng: {int(total):,} | CK ({discount_code}): {int(discount):,} | VAT 10%: {int(vat):,} -> Tổng: {int(final_total):,} VND [{category}]")
        else:
            print(f"[{order_id}] tiền hàng: {int(total):,} | CK {int(discount):,} | VAT 10%: {int(vat):,} -> Tổng: {int(final_total):,} VND [{category}]")

    except ValueError:
        print(f"Xử lý lỗi [{order_id}]: Số tiền '{raw_total}' không hợp lệ! Bỏ qua đơn hàng.")




orders = [
    {"id": "DH01", "total": "12500000", "discount_code": "VIP10", "is_vip": True},
    {"id": "DH02", "total": "450000", "discount_code": "INVALID", "is_vip": False},
    {"id": "DH03", "total": "ABC_ERROR", "discount_code": "", "is_vip": False},
    {"id": "DH04", "total": "8500000", "discount_code": "VIP20", "is_vip": True}
]

for o in orders:
    safe_process_invoice(o["id"], o["total"], o["discount_code"], o["is_vip"])