from django.shortcuts import render, redirect
import mysql.connector

def insert_data(product_name, product_id, category, quantity, price, supplier):
    conn = mysql.connector.connect(
        host="product-db.cdcm6oeeccah.ap-south-1.rds.amazonaws.com",
        user="admin",
        password="ttylmaster12",
        database="pdb"
    )

    cursor = conn.cursor()

    try:
        sql = """
        INSERT INTO Product(product_name, product_id, category, quantity, price, supplier)
        VALUES (%s, %s, %s, %s, %s, %s)
        """

        values = (product_name, product_id, category, quantity, price, supplier)
        cursor.execute(sql, values)
        conn.commit()
        print(cursor.rowcount, "Product Added")
        cursor.close()
        conn.close()

        return True
    
    except Exception as e:
        return e
    

def product_list(request):
    conn = mysql.connector.connect(
        host="product-db.cdcm6oeeccah.ap-south-1.rds.amazonaws.com",
        user="admin",
        password="ttylmaster12",
        database="pdb"
    )

    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT id, product_name, product_id, category, quantity, price, supplier FROM Product")
        products = cursor.fetchall()
    except Exception as e:
        products = []
        print(f"Error fetching products: {e}")
    finally:
        cursor.close()
        conn.close()

    return render(request, 'index.html', {'products': products})


def product_save(request):
    if request.method == "POST":
        p_name = request.POST.get('product_name')
        p_id = request.POST.get('product_id')
        category = request.POST.get('category')
        quantity = request.POST.get('quantity', 0)
        price = request.POST.get('price')
        supplier = request.POST.get('supplier')

        conn = mysql.connector.connect(
            host="product-db.cdcm6oeeccah.ap-south-1.rds.amazonaws.com",
            user="admin",
            password="ttylmaster12",
            database="pdb"
        )

        cursor = conn.cursor()
        
        try:
            sql = """
                INSERT INTO Product (product_name, product_id, category, quantity, price, supplier) 
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            values = (p_name, p_id, category, quantity, price, supplier)
            cursor.execute(sql, values)
            conn.commit()

        except Exception as e:
            print(f"Error adding product: {e}")

        finally:
            cursor.close()
            conn.close()
            
        return redirect('product_list')

    return render(request, 'add.html')


def product_update(request, product_id):
    conn = mysql.connector.connect(
        host="product-db.cdcm6oeeccah.ap-south-1.rds.amazonaws.com",
        user="admin",
        password="ttylmaster12",
        database="pdb"
    )

    cursor = conn.cursor(dictionary=True)
    product = None

    try:
        cursor.execute("SELECT id, product_name, product_id, category, quantity, price, supplier FROM Product WHERE product_id = %s", (product_id,))
        product = cursor.fetchone()
    except Exception as e:
        print(f"Error fetching product for update: {e}")

    if request.method == "POST":
        p_name = request.POST.get('product_name')
        category = request.POST.get('category')
        quantity = request.POST.get('quantity', 0)
        price = request.POST.get('price')
        supplier = request.POST.get('supplier')

        try:
            sql = """
                UPDATE Product 
                SET product_name = %s, category = %s, quantity = %s, price = %s, supplier = %s 
                WHERE product_id = %s
            """
            values = (p_name, category, quantity, price, supplier, product_id)
            cursor.execute(sql, values)
            conn.commit()

        except Exception as e:
            print(f"Error updating product: {e}")

        finally:
            cursor.close()
            conn.close()
            
        return redirect('product_list')

    cursor.close()
    conn.close()

    return render(request, 'update.html', {'product': product})


def product_delete(request, product_id):
    conn = mysql.connector.connect(
        host="product-db.cdcm6oeeccah.ap-south-1.rds.amazonaws.com",
        user="admin",
        password="ttylmaster12",
        database="pdb"
    )

    cursor = conn.cursor()

    try:
        sql = "DELETE FROM Product WHERE product_id = %s"
        cursor.execute(sql, (product_id,))
        conn.commit()

    except Exception as e:
        print(f"Error deleting product: {e}")
        
    finally:
        cursor.close()
        conn.close()

    return redirect('product_list')