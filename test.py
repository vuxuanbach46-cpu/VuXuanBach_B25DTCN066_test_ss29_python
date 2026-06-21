
class Product:
  def __init__(self, id , name , price , quantity_sold , discount ):
    self.id = id 
    self.name = name
    self.price = price
    self.quantity_sold = quantity_sold
    self.discount = discount 
    self.total_revenue = 0.0
    self.revenue_type = ""
    
  # Tổng doanh thu
  def calculate_revenue(self):
    self.total_revenue = self.price * self.quantity_sold - self.discount
    
  # Phân loại doanh thu
  def classify_revenue(self):
    if self.total_revenue > 50_000_000 :
      self.revenue_type = "Cao"
    elif self.total_revenue > 20_000_000:
      self.revenue_type = "Khá"
    elif self.total_revenue > 5_000_000 :
      self.revenue_type = "Trung bình"
    elif self.total_revenue >= 0 :
      self.revenue_type = "Thấp"
      
class ProductManager :
  def __init__(self):
    self.products = []
    
  # sản phẩm 
  @staticmethod
  def index_id_product(products_list , id):
    for value in products_list :
      if value.id == id :
        return value
    return -1
  
  # Không được để trống
  @staticmethod
  def input_not_entry(message):
    while True :
      value = input(message).strip()
      if not value :
        print("Không được để trống")
        continue
      return value
    
  # Phải nhập dạng float hoặc int 
  @staticmethod
  def input_not_str(message , type) :
    while True :
      value = ProductManager.input_not_entry(message)
      
      try :
        value = type(value)
      except :
        print("Vui lòng nhập dạng số !!")
        continue
      
      if value < 0 :
        print("Vui lòng nhập > 0")
        continue
      
      return value
    
  # Thêm mới 
  def add_product(self) :
    while True :
      id =  ProductManager.input_not_entry("\nNhập id sản phẩm: ").upper()
      
      value_product = ProductManager.index_id_product(self.products , id)
      
      if value_product != -1 :
        print("Lỗi mã sản phẩm đã tồn tại !!")
        continue
      
      break
    
    name = ProductManager.input_not_entry("Nhập tên sản phẩm mới: ")
    price = ProductManager.input_not_str("Nhập giá sản phẩm mới: " , float)
    
    while True :
      quantity_sold = ProductManager.input_not_str("Nhập số lượng sản phẩm đã bán: " , int)
      if quantity_sold > 10_000 :
        print("Số lượng đã bán phải là số nguyên từ 0 đến 10,000")
        continue
      break
    
    discount = ProductManager.input_not_str("Nhập số tiền giảm giá: " , float)
    
    new_product = Product(id , name , price , quantity_sold , discount)
    new_product.calculate_revenue()
    new_product.classify_revenue()
    
    self.products.append(new_product)
    print("Thêm sản phẩm thành công !!")
      
  # Hiển thị 
  def show_product(self) :
    if not self.products:
      print("Không có sản phẩm")
      return
    print("\n---- Danh sách sản phẩm ----")
    print("Mã sản phẩm   | Tên sản phẩm    | Giá bán   | Số lượng đã bán    | Giảm giá      | Tổng doanh thu     | Loại doanh thu ")
    for value in self.products :
      print(f"{value.id}   | {value.name}   | {value.price} VNĐ | {value.quantity_sold}  | {value.discount} VNĐ | {value.total_revenue} VNĐ| {value.revenue_type}")

  # Cập nhật sản phẩm 
  def update_product(self):
    while True :
      id =  ProductManager.input_not_entry("\nNhập id sản phẩm: ").upper()
      
      value_product = ProductManager.index_id_product(self.products , id)
      
      if value_product == -1 :
        print("Lỗi mã sản phẩm không tồn tại !!")
        continue
      
      break
    
    price = ProductManager.input_not_str("Nhập giá sản phẩm cần cập nhật: " , float)
    
    while True :
      quantity_sold = ProductManager.input_not_str("Nhập số lượng sản phẩm đã bán: " , int)
      if quantity_sold > 10_000 :
        print("Số lượng đã bán phải là số nguyên từ 0 đến 10,000")
        continue
      break
    
    discount = ProductManager.input_not_str("Nhập số tiền giảm giá: " , float)
    
    
    value_product.price = price
    value_product.quantity_sold = quantity_sold
    value_product.discount = discount
    value_product.calculate_revenue()
    value_product.classify_revenue()
    
  # Xóa sản phẩm
  def delete_product(self) :
    while True :
      id =  ProductManager.input_not_entry("\nNhập id sản phẩm: ").upper()
      
      value_product = ProductManager.index_id_product(self.products , id)
      
      if value_product == -1 :
        print("Lỗi mã sản phẩm không tồn tại !!")
        continue
      
      break
    
    confirm_delete = ProductManager.input_not_entry("Bạn có chắc muốn xóa sản phẩm này không? (Y/N): ").upper()
    if confirm_delete == "Y" :
      value_product = ProductManager.index_id_product(self.products , id)
      self.products.remove(value_product)
      print("\nĐã xóa thành công !!")
    else :
      print("Đã hủy xóa !!")
      return
  
  # Tìm kiếm sản phẩm 
  def find_product_by_name(self) :
    key_word = ProductManager.input_not_entry("Nhập tên sản phẩm cần tìm: ").lower()
    
    check = False
    
    for value in self.products :
      if key_word in value.name.lower() :
        check = True
        print(f"{value.id}   | {value.name}   | {value.price} VNĐ | {value.quantity_sold}  | {value.discount} VNĐ | {value.total_revenue} VNĐ| {value.revenue_type}")
        
    if not check :
      print("Không tìm thấy sản phẩm tương ứng !!")
      
  # Thống kê doanh thu 
  def revenue_statistics(self) :
    shor = 0 
    medium = 0 
    rather = 0 
    high = 0 
    for value in self.products :
      if value.revenue_type == "Thấp" :
        shor += 1
      elif value.revenue_type == "Trung bình" :
        medium += 1
      elif value.revenue_type == "Khá" :
        rather += 1
      elif value.revenue_type == "Cao" :
        high += 1
    
    print(f"""---- THỐNG KÊ DOANH THU ----
Thấp : {shor}
Trung bình : {medium}
Khá : {rather}
Cao : {high}""")



def main() :
  manager = ProductManager()
  while True :
    choice = input("""================ MENU ================
    1. Hiển thị danh sách sản phẩm
    2. Thêm sản phẩm mới
    3. Cập nhật sản phẩm
    4. Xóa sản phẩm
    5. Tìm kiếm sản phẩm
    6. Thống kê doanh thu
    7. Thoát
  =====================================
  Nhập lựa chọn của bạn:
  """)
    match choice :
      case "1" :
        manager.show_product()
      case "2" :
        manager.add_product()
      case "3" :
        manager.update_product()
      case "4" :
        manager.delete_product()
      case "5" :
        manager.find_product_by_name()
      case "6" :
        manager.revenue_statistics()
      case "7" :
        print(" Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
        break
      case _ :
        print("Vui lòng chọn từ 1 đến 7")
        continue
      
if __name__ == "__main__" :
  main()