import tkinter as tk
from tkinter import messagebox, ttk
import datetime
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from infrastructure.repositories.repositories import (
    CanchaRepository, ReservaRepository, PagoRepository
)
from application.use_cases.use_cases import (
    AgregarCancha, CrearReserva, CancelarReserva, RegistrarPago
)
from domain.value_objects.dinero import Dinero

# ── Infraestructura y Use Cases (composición raíz) ──────────────
cancha_repo  = CanchaRepository()
reserva_repo = ReservaRepository()
pago_repo    = PagoRepository()

uc_agregar_cancha  = AgregarCancha(cancha_repo)
uc_crear_reserva   = CrearReserva(cancha_repo, reserva_repo)
uc_cancelar_reserva = CancelarReserva(reserva_repo)
uc_registrar_pago  = RegistrarPago(reserva_repo, pago_repo)

# Seed de datos
for nombre, tipo, precio in [
    ("Cancha Norte",   "Fútbol",  20.0),
    ("Cancha Sur",     "Tenis",   15.0),
    ("Cancha Central", "Básquet", 18.0),
]:
    uc_agregar_cancha.ejecutar(nombre, tipo, precio)

# ── Ventana principal ───────────────────────────────────────────
root = tk.Tk()
root.title("Sistema de Canchas Deportivas")
root.geometry("900x620")
root.resizable(False, False)
root.configure(bg="#f0f0f0")

nb = ttk.Notebook(root)
nb.pack(fill="both", expand=True, padx=10, pady=10)

# =============================================================
# PESTAÑA 1 — CANCHAS
# =============================================================
tab_canchas = tk.Frame(nb, bg="#f0f0f0")
nb.add(tab_canchas, text=" Canchas")

tk.Label(tab_canchas, text="Sistema de Canchas Deportivas",
         font=("Arial", 16, "bold"), bg="#f0f0f0", fg="#2c3e50").pack(pady=(15, 5))
tk.Label(tab_canchas, text="Gestión de canchas registradas",
         font=("Arial", 10), bg="#f0f0f0", fg="#7f8c8d").pack()

frm_add = tk.LabelFrame(tab_canchas, text="  Agregar nueva cancha  ",
                         bg="#f0f0f0", font=("Arial", 10, "bold"), fg="#2980b9", padx=10, pady=8)
frm_add.pack(fill="x", padx=20, pady=10)

tk.Label(frm_add, text="Nombre:",   bg="#f0f0f0").grid(row=0, column=0, sticky="e", padx=5, pady=4)
tk.Label(frm_add, text="Tipo:",     bg="#f0f0f0").grid(row=0, column=2, sticky="e", padx=5, pady=4)
tk.Label(frm_add, text="Precio/h:", bg="#f0f0f0").grid(row=0, column=4, sticky="e", padx=5, pady=4)

ent_nombre_c = tk.Entry(frm_add, width=18); ent_nombre_c.grid(row=0, column=1, padx=5)
combo_tipo   = ttk.Combobox(frm_add, values=["Fútbol","Tenis","Básquet","Volleyball","Pádel"],
                             width=12, state="readonly")
combo_tipo.set("Fútbol"); combo_tipo.grid(row=0, column=3, padx=5)
ent_precio_c = tk.Entry(frm_add, width=8); ent_precio_c.grid(row=0, column=5, padx=5)

def agregar_cancha():
    try:
        precio = float(ent_precio_c.get().strip())
        cancha = uc_agregar_cancha.ejecutar(ent_nombre_c.get(), combo_tipo.get(), precio)
        ent_nombre_c.delete(0, tk.END); ent_precio_c.delete(0, tk.END)
        actualizar_tabla_canchas()
        actualizar_combos_reserva()
        messagebox.showinfo(" Éxito", f"Cancha '{cancha.nombre}' agregada correctamente.")
    except ValueError as e:
        messagebox.showwarning("Error de validación", str(e))

tk.Button(frm_add, text=" Agregar", bg="#27ae60", fg="white", font=("Arial", 10, "bold"),
          relief="flat", padx=10, command=agregar_cancha).grid(row=0, column=6, padx=10)

cols_c = ("ID", "Nombre", "Tipo", "Precio/hora", "Estado")
tree_canchas = ttk.Treeview(tab_canchas, columns=cols_c, show="headings", height=10)
for col in cols_c:
    tree_canchas.heading(col, text=col)
    tree_canchas.column(col, anchor="center", width=150 if col == "Nombre" else 100)
tree_canchas.pack(padx=20, pady=5, fill="x")

def actualizar_tabla_canchas():
    for row in tree_canchas.get_children(): tree_canchas.delete(row)
    for c in cancha_repo.obtener_todas():
        tree_canchas.insert("", "end", values=(
            c.id, c.nombre, c.tipo,
            f"${c.precio_hora.monto:.2f}", "Activa" if c.activa else "Inactiva"
        ))

actualizar_tabla_canchas()

# =============================================================
# PESTAÑA 2 — RESERVAS
# =============================================================
tab_reservas = tk.Frame(nb, bg="#f0f0f0")
nb.add(tab_reservas, text=" Reservas")

tk.Label(tab_reservas, text="Gestión de Reservas",
         font=("Arial", 14, "bold"), bg="#f0f0f0", fg="#2c3e50").pack(pady=(12, 2))

frm_res = tk.LabelFrame(tab_reservas, text="  Nueva reserva  ",
                         bg="#f0f0f0", font=("Arial", 10, "bold"), fg="#2980b9", padx=10, pady=8)
frm_res.pack(fill="x", padx=20, pady=8)

tk.Label(frm_res, text="Cancha:",      bg="#f0f0f0").grid(row=0, column=0, sticky="e", padx=5, pady=4)
tk.Label(frm_res, text="Cliente:",     bg="#f0f0f0").grid(row=0, column=2, sticky="e", padx=5, pady=4)
tk.Label(frm_res, text="Fecha:",       bg="#f0f0f0").grid(row=1, column=0, sticky="e", padx=5, pady=4)
tk.Label(frm_res, text="Hora inicio:", bg="#f0f0f0").grid(row=1, column=2, sticky="e", padx=5, pady=4)
tk.Label(frm_res, text="Hora fin:",    bg="#f0f0f0").grid(row=1, column=4, sticky="e", padx=5, pady=4)

combo_cancha_res = ttk.Combobox(frm_res, width=22, state="readonly")
combo_cancha_res.grid(row=0, column=1, padx=5)
ent_cliente = tk.Entry(frm_res, width=20); ent_cliente.grid(row=0, column=3, padx=5)
ent_fecha   = tk.Entry(frm_res, width=12)
ent_fecha.insert(0, datetime.date.today().strftime("%d/%m/%Y"))
ent_fecha.grid(row=1, column=1, padx=5)

horas_disp = [f"{h:02d}:00" for h in range(7, 23)]
combo_hi = ttk.Combobox(frm_res, values=horas_disp, width=8, state="readonly")
combo_hi.set("08:00"); combo_hi.grid(row=1, column=3, padx=5)
combo_hf = ttk.Combobox(frm_res, values=horas_disp, width=8, state="readonly")
combo_hf.set("09:00"); combo_hf.grid(row=1, column=5, padx=5)

def actualizar_combos_reserva():
    opciones = [f"{c.id} - {c.nombre} (${c.precio_hora.monto:.0f}/h)"
                for c in cancha_repo.obtener_activas()]
    combo_cancha_res["values"] = opciones
    if opciones: combo_cancha_res.current(0)

actualizar_combos_reserva()

def hacer_reserva():
    sel = combo_cancha_res.get()
    if not sel: messagebox.showwarning("Sin cancha", "Selecciona una cancha."); return
    cid = int(sel.split(" - ")[0])
    try:
        reserva = uc_crear_reserva.ejecutar(
            cid, ent_cliente.get(), ent_fecha.get(), combo_hi.get(), combo_hf.get()
        )
        messagebox.showinfo("Reserva creada",
            f"Reserva #{reserva.id} creada\nCliente: {reserva.cliente}\n"
            f"Fecha: {reserva.fecha}  {reserva.horario.hora_inicio}–{reserva.horario.hora_fin}\n"
            f"Costo: ${reserva.costo.monto:.2f}")
        ent_cliente.delete(0, tk.END)
        actualizar_tabla_reservas()
        actualizar_combo_pago()
    except ValueError as e:
        messagebox.showerror("Error", str(e))

tk.Button(frm_res, text=" Reservar", bg="#2980b9", fg="white", font=("Arial", 10, "bold"),
          relief="flat", padx=10, command=hacer_reserva).grid(row=1, column=6, padx=10)

cols_r = ("ID", "Cliente", "Cancha", "Fecha", "Horario", "Costo", "Estado", "Pago")
tree_reservas = ttk.Treeview(tab_reservas, columns=cols_r, show="headings", height=9)
anchos_r = {"ID": 40, "Cliente": 120, "Cancha": 120, "Fecha": 90,
            "Horario": 110, "Costo": 70, "Estado": 90, "Pago": 90}
for col in cols_r:
    tree_reservas.heading(col, text=col)
    tree_reservas.column(col, anchor="center", width=anchos_r[col])
tree_reservas.pack(padx=20, pady=5, fill="x")

def cancelar_reserva():
    sel = tree_reservas.focus()
    if not sel: messagebox.showwarning("Sin selección", "Selecciona una reserva."); return
    rid = int(tree_reservas.item(sel)["values"][0])
    if messagebox.askyesno("Confirmar", f"¿Cancelar la reserva #{rid}?"):
        try:
            uc_cancelar_reserva.ejecutar(rid)
            actualizar_tabla_reservas()
            actualizar_combo_pago()
            messagebox.showinfo( "Reserva cancelada.")
        except ValueError as e:
            messagebox.showerror("Error", str(e))

tk.Button(tab_reservas, text="Cancelar reserva seleccionada", bg="#e74c3c", fg="white",
          font=("Arial", 9, "bold"), relief="flat", padx=10, command=cancelar_reserva).pack(pady=4)

def actualizar_tabla_reservas():
    for row in tree_reservas.get_children(): tree_reservas.delete(row)
    for r in reserva_repo.obtener_todas():
        tree_reservas.insert("", "end", values=(
            r.id, r.cliente, r.cancha_nombre, r.fecha,
            f"{r.horario.hora_inicio}–{r.horario.hora_fin}",
            f"${r.costo.monto:.2f}", r.estado.upper(),
            " PAGADO" if r.pagado else "⏳ PENDIENTE"
        ))

# =============================================================
# PESTAÑA 3 — PAGOS
# =============================================================
tab_pagos = tk.Frame(nb, bg="#f0f0f0")
nb.add(tab_pagos, text=" Pagos")

tk.Label(tab_pagos, text="Registro de Pagos",
         font=("Arial", 14, "bold"), bg="#f0f0f0", fg="#2c3e50").pack(pady=(12, 2))

frm_pago = tk.LabelFrame(tab_pagos, text="  Registrar pago  ",
                          bg="#f0f0f0", font=("Arial", 10, "bold"), fg="#2980b9", padx=10, pady=8)
frm_pago.pack(fill="x", padx=20, pady=8)

tk.Label(frm_pago, text="Reserva:",        bg="#f0f0f0").grid(row=0, column=0, sticky="e", padx=5, pady=4)
tk.Label(frm_pago, text="Método de pago:", bg="#f0f0f0").grid(row=0, column=2, sticky="e", padx=5, pady=4)
tk.Label(frm_pago, text="Monto recibido:", bg="#f0f0f0").grid(row=0, column=4, sticky="e", padx=5, pady=4)

combo_res_pago = ttk.Combobox(frm_pago, width=32, state="readonly")
combo_res_pago.grid(row=0, column=1, padx=5)
combo_metodo = ttk.Combobox(frm_pago, values=["Efectivo", "Tarjeta", "Transferencia"],
                             width=14, state="readonly")
combo_metodo.set("Efectivo"); combo_metodo.grid(row=0, column=3, padx=5)
ent_monto = tk.Entry(frm_pago, width=10); ent_monto.grid(row=0, column=5, padx=5)

lbl_monto_req = tk.Label(frm_pago, text="Monto requerido: —", bg="#f0f0f0", fg="#7f8c8d")
lbl_monto_req.grid(row=1, column=0, columnspan=3, sticky="w", padx=5)

def actualizar_combo_pago():
    pendientes = reserva_repo.obtener_pendientes_pago()
    combo_res_pago["values"] = [
        f"#{r.id} - {r.cliente} | {r.cancha_nombre} | {r.fecha} | ${r.costo.monto:.2f}"
        for r in pendientes
    ]
    if pendientes:
        combo_res_pago.current(0)
        on_select_reserva_pago(None)
    else:
        combo_res_pago.set("")
        lbl_monto_req.config(text="Monto requerido: —")

def on_select_reserva_pago(event):
    sel = combo_res_pago.get()
    if not sel: return
    rid = int(sel.split(" - ")[0].replace("#", ""))
    r = reserva_repo.obtener_por_id(rid)
    if r: lbl_monto_req.config(text=f"Monto requerido: ${r.costo.monto:.2f}")

combo_res_pago.bind("<<ComboboxSelected>>", on_select_reserva_pago)

def registrar_pago():
    sel = combo_res_pago.get()
    if not sel: messagebox.showwarning("Sin reserva", "No hay reservas pendientes."); return
    rid = int(sel.split(" - ")[0].replace("#", ""))
    try:
        monto = float(ent_monto.get().strip())
        pago = uc_registrar_pago.ejecutar(rid, combo_metodo.get(), monto)
        ent_monto.delete(0, tk.END)
        actualizar_tabla_reservas()
        actualizar_combo_pago()
        actualizar_tabla_pagos()
        messagebox.showinfo("Pago registrado",
            f"Pago registrado correctamente.\nMétodo: {pago.metodo}\nVuelto: ${pago.vuelto.monto:.2f}")
    except ValueError as e:
        messagebox.showerror("Error", str(e))

tk.Button(frm_pago, text="Registrar pago", bg="#8e44ad", fg="white",
          font=("Arial", 10, "bold"), relief="flat", padx=10,
          command=registrar_pago).grid(row=0, column=6, padx=10)

cols_p = ("ID", "Reserva #", "Cliente", "Monto", "Método", "Vuelto", "Fecha Pago")
tree_pagos = ttk.Treeview(tab_pagos, columns=cols_p, show="headings", height=10)
anchos_p = {"ID": 40, "Reserva #": 80, "Cliente": 130, "Monto": 80,
            "Método": 100, "Vuelto": 80, "Fecha Pago": 130}
for col in cols_p:
    tree_pagos.heading(col, text=col)
    tree_pagos.column(col, anchor="center", width=anchos_p[col])
tree_pagos.pack(padx=20, pady=5, fill="x")

def actualizar_tabla_pagos():
    for row in tree_pagos.get_children(): tree_pagos.delete(row)
    for p in pago_repo.obtener_todos():
        tree_pagos.insert("", "end", values=(
            p.id, p.reserva_id, p.cliente,
            f"${p.monto.monto:.2f}", p.metodo,
            f"${p.vuelto.monto:.2f}", p.fecha_pago
        ))

# =============================================================
# PESTAÑA 4 — DISPONIBILIDAD
# =============================================================
tab_disp = tk.Frame(nb, bg="#f0f0f0")
nb.add(tab_disp, text=" Disponibilidad")

tk.Label(tab_disp, text="Consultar Disponibilidad",
         font=("Arial", 14, "bold"), bg="#f0f0f0", fg="#2c3e50").pack(pady=(12, 2))

frm_disp = tk.Frame(tab_disp, bg="#f0f0f0"); frm_disp.pack(pady=8)
tk.Label(frm_disp, text="Fecha (DD/MM/AAAA):", bg="#f0f0f0", font=("Arial", 10)).pack(side="left", padx=5)
ent_fecha_disp = tk.Entry(frm_disp, width=14, font=("Arial", 10))
ent_fecha_disp.insert(0, datetime.date.today().strftime("%d/%m/%Y"))
ent_fecha_disp.pack(side="left", padx=5)

txt_disp = tk.Text(tab_disp, height=22, width=80, font=("Courier", 10),
                   bg="#2c3e50", fg="#ecf0f1", relief="flat", padx=10, pady=8)
txt_disp.pack(padx=20, pady=5)

def consultar_disponibilidad():
    fecha = ent_fecha_disp.get().strip()
    try:
        datetime.datetime.strptime(fecha, "%d/%m/%Y")
    except:
        messagebox.showerror("Error", "Formato de fecha inválido. Usa DD/MM/AAAA."); return
    txt_disp.config(state="normal"); txt_disp.delete("1.0", tk.END)
    txt_disp.insert(tk.END, f"  Disponibilidad para el {fecha}\n")
    txt_disp.insert(tk.END, "  " + "═" * 50 + "\n\n")
    for cancha in cancha_repo.obtener_activas():
        ocupadas = reserva_repo.obtener_por_cancha_y_fecha(cancha.id, fecha)
        txt_disp.insert(tk.END,
            f"  🏟️  {cancha.nombre}  ({cancha.tipo})  —  ${cancha.precio_hora.monto:.0f}/hora\n")
        if ocupadas:
            for r in ocupadas:
                txt_disp.insert(tk.END,
                    f"     {r.horario.hora_inicio} – {r.horario.hora_fin}  →  {r.cliente}\n")
        else:
            txt_disp.insert(tk.END, "  Disponible todo el día\n")
        txt_disp.insert(tk.END, "\n")
    txt_disp.config(state="disabled")

tk.Button(tab_disp, text="Consultar", bg="#16a085", fg="white",
          font=("Arial", 10, "bold"), relief="flat", padx=14, pady=4,
          command=consultar_disponibilidad).pack()

consultar_disponibilidad()
root.mainloop()