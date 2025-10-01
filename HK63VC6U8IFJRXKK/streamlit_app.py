import uuid
import streamlit as st
import pandas as pd
from datetime import datetime
from snowflake.snowpark.context import get_active_session

# --- Configuración de la Página ---
# st.set_page_config(layout="centered")

# st.set_page_config(
#     layout="centered",
#     initial_sidebar_state="expanded"
# )

# st.markdown(
#     """
#     <style>
#     .sidebar .sidebar-content {
#         display: flex;
#         flex-direction: column;
#         align-items: center;
#     }
#     .nav-button {
#         background-color: transparent;
#         border: 1px solid #555;
#         border-radius: 8px;
#         padding: 8px;
#         margin: 6px 0px;
#         width: 180px;
#         text-align: center;
#         font-weight: 500;
#         color: white;
#     }
#     .nav-button:hover {
#         background-color: #333;
#         border: 1px solid #00784e;
#     }
#     </style>
#     """,
#     unsafe_allow_html=True
# )
# with st.sidebar:
#     st.image(
#         "https://www.elcorteingles.es/recursos/informacioncorporativa/img/portal/2017/07/06/el-corte-ingles-triangulo.png",
#         width=200
#     )
#     st.markdown('<div class="nav-button">Home</div>', unsafe_allow_html=True)
#     st.markdown('<div class="nav-button">gery</div>', unsafe_allow_html=True)

# # Set the initial page state
# if 'page' not in st.session_state:
#     st.session_state.page = 'Home'

# # --- Función de Navegación ---
# def navigate_to(page_name):
#     st.session_state.page = page_name

# # --- 1. Configuración y CSS para los Botones de Streamlit ---
# st.set_page_config(
#     layout="centered",
#     initial_sidebar_state="expanded"
# )

# st.markdown(
#     """
#     <style>
#     /* Estilo para centrar el contenido del sidebar */
#     [data-testid="stSidebar"] > div {
#         align-items: center;
#         text-align: center;
#     }
    
#     /* Ocultar el texto de la etiqueta si usas st.button */
#     .stButton > button {
#         /* Estilo base de tu nav-button, aplicado al botón nativo de Streamlit */
#         background-color: transparent !important;
#         border: 1px solid #555 !important;
#         border-radius: 8px !important;
#         padding: 8px !important;
#         margin: 6px 0px !important;
#         width: 180px !important;
#         text-align: center !important;
#         font-weight: 500 !important;
#         color: white !important;
#         box-shadow: none !important; /* Elimina sombras por defecto */
#     }
    
#     .stButton > button:hover {
#         background-color: #333 !important;
#         border: 1px solid #00784e !important; /* Color de hover que especificaste */
#     }
    
#     /* Estilo para el botón ACTIVO (simulando selección, aunque st.button no tiene estado 'activo' nativo) */
#     /* Para esto, se necesita envolver el botón y añadir una clase condicional, lo cual es más complejo.
#        Usaremos solo el hover por ahora, ya que la navegación cambia el contenido. */
#     </style>
#     """,
#     unsafe_allow_html=True
# )

# # --- 2. Contenido del Sidebar ---
# with st.sidebar:
    
    
#     # # Botón Home (llama a la función con el nombre de la página)
#     st.button(
#         'Home', 
#         on_click=navigate_to, 
#         args=('Home',) # Pasa 'Home' como argumento a navigate_to
#     )
    
#     # Botón Instrucciones
#     st.button(
#         'Instrucciones', 
#         on_click=navigate_to, 
#         args=('Instrucciones',) # Pasa 'Instrucciones' como argumento a navigate_to
#     )

# def inicio():
#     pass
    
# if __name__ == "__main__":
#     inicio()
    
# pg = st.navigation([
#     st.Page("Instrucciones.py", title="Manual de Usuario"),
#     st.Page(inicio, title="Inicio"),
# ])
# pg.run()

# --- 1. Funciones de Contenido de Página ---
# Esta función es el contenido de tu página de "Inicio"
# --- 1. Funciones de Contenido de Página ---

def inicio():
    # Asegúrate de que tu función de inicio tenga contenido
    pass

# --- 2. Definición del Objeto de Navegación ---
# NOTA: Estás redefiniendo 'pg' dos veces en el código original.
# Solo se necesita una definición. La clave del estado es 'st.navigation'
pg = st.navigation([
    st.Page("Instrucciones.py", title="Manual de Usuario"), # Título exacto: "Manual de Usuario"
    st.Page(inicio, title="Inicio"),                     # Título exacto: "Inicio"
])


# --- 3. Función para Navegar (CORREGIDA) ---
# Ahora la función usa el TÍTULO de la página para actualizar el estado,
# que es lo que espera la versión de st.navigation que estás usando.
def navigate_to_page(page_title):
    # La clave por defecto que usa el objeto pg es 'st.navigation'.
    # El valor debe ser el título de la página a la que quieres ir.
    st.session_state['st.navigation'] = page_title 
    
# --- 4. Configuración y CSS Personalizado ---
st.set_page_config(
    layout="centered",
    initial_sidebar_state="expanded"
)

st.markdown(
    """
    <style>
    /* 1. OCULTAR LA NAVEGACIÓN PREDETERMINADA DE ST.NAVIGATION */
    [data-testid="stSidebarNav"] {
        display: none; 
    }
    
    /* 2. CENTRAR EL CONTENIDO GENERAL DEL SIDEBAR (Logo, Botones) */
    [data-testid="stSidebar"] > div {
        align-items: center;
        text-align: center;
    }
    
    /* 3. ESTILO PARA st.button (Tus botones personalizados) */
    .stButton > button {
        background-color: transparent !important;
        border: 1px solid #555 !important;
        border-radius: 8px !important;
        padding: 8px !important;
        margin: 6px 0px !important;
        width: 180px !important;
        text-align: center !important;
        font-weight: 500 !important;
        color: white !important;
        box-shadow: none !important;
    }
    
    .stButton > button:hover {
        background-color: #333 !important;
        border: 1px solid #00784e !important;
    }
    
    /* Para simular el highlight del botón activo, se puede usar CSS
       basado en st.session_state, pero es muy avanzado. Por ahora,
       nos enfocamos en la funcionalidad. */
    </style>
    """,
    unsafe_allow_html=True
)

# --- 5. Implementación de los Botones en el Sidebar ---
with st.sidebar:
    st.image(
        "https://www.elcorteingles.es/recursos/informacioncorporativa/img/portal/2017/07/06/el-corte-ingles-triangulo.png",
        width=200
    )
    st.markdown("---")
    
    # Botón HOME (Pasa el TÍTULO "Inicio" como argumento)
    st.button(
        'Inicio', 
        on_click=navigate_to_page, 
        args=('Inicio',), # Pasa el título exacto de la página
        key='btn_home' 
    )
    
    # Botón INSTRUCCIONES (Pasa el TÍTULO "Manual de Usuario" como argumento)
    st.button(
        'Manual de Usuario', 
        on_click=navigate_to_page, 
        args=('Manual de Usuario',), # Pasa el título exacto de la página
        key='btn_instrucciones'
    )


# --- 6. Ejecución de la Aplicación ---
if __name__ == "__main__":
    # st.navigation.run() debe ser la última línea
    pg.run()

# Obtener la sesión activa de Snowflake
session = get_active_session()

# Limpiar la caché de datos de Streamlit
st.cache_data.clear()

def obtener_entorno():
    """
    Determina el entorno actual (DES, PRE, PRO) basado en el ACCOUNT_LOCATOR.
    """
    try:
        # st.write("Obteniendo CURRENT_ACCOUNT de la cuenta actual...")
        query_current_account = "SELECT CURRENT_ACCOUNT() AS CURRENT_ACCOUNT"
        current_account = session.sql(query_current_account).collect()[0]['CURRENT_ACCOUNT']
        # st.write(f"CURRENT_ACCOUNT: {current_account}")

        # Obtener el nombre de la cuenta usando el ACCOUNT_LOCATOR
        query_account_info = f"""
            SELECT ACCOUNT_NAME
            FROM SNOWFLAKE.ORGANIZATION_USAGE.ACCOUNTS
            WHERE ACCOUNT_LOCATOR = '{current_account}'
        """
        # st.text(f"Ejecutando consulta para obtener ACCOUNT_NAME: {query_account_info}")
        result_account_info = session.sql(query_account_info).collect()

        if not result_account_info:
            st.error(f"No se encontró información para el ACCOUNT_LOCATOR {current_account}.")
            st.stop()

        account_name = result_account_info[0]['ACCOUNT_NAME']
        # st.write(f"Account Name: {account_name}")

        # Extraer el entorno del nombre de la cuenta
        entorno = account_name.split('_')[-1].upper()
        st.write(f"Entorno determinado: {entorno}")
        return entorno
    except Exception as e:
        st.error(f"Error al determinar el entorno: {e}")
        st.stop()

# Obtener el entorno actual
env = obtener_entorno()

warehouse = f"COMPUTE_WH"

def set_warehouse(warehouse):
    """Establece el warehouse predeterminado para la sesión."""
    try:
        query_set_warehouse = f"USE WAREHOUSE {warehouse}"
        # st.text(f"Ejecutando consulta para establecer el warehouse: {query_set_warehouse}")
        session.sql(query_set_warehouse).collect()
        # st.success(f"Warehouse establecido a: {warehouse}")
        return warehouse
    except Exception as e:
        st.error(f"Error al establecer el warehouse {warehouse}: {e}")
        st.stop()

# Establecer el warehouse al inicio de la sesión
current_warehouse = set_warehouse(warehouse)

def ejecutar_consulta(query):
    """Ejecuta una consulta SQL en Snowflake y devuelve los resultados."""
    try:
        # st.text(f"Ejecutando consulta: {query}")
        cur = session.sql(query)
        return cur.collect()
    except Exception as e:
        st.error(f"Error ejecutando consulta: {e}\nConsulta: {query}")
        return []

def log_operacion(username, role, query, accion, status):
    """Registra una operación en la tabla de logs con la acción y el estado."""
    # (Asumiendo que 'env' está definido globalmente)
    try:
        log_query = f"""
            INSERT INTO DB_INGESTION_TOOLS_DES.LOGS.LOG_OBJECTS_HISTORY
            (CO_ENVIRONMENT, CO_USER, CO_ROLE, CO_ACTION, DS_DETAILS, CO_STATUS)
            SELECT
                '{env}',
                '{username}',
                '{role}',
                '{accion.upper()}',
                OBJECT_CONSTRUCT(
                    'query', '{query.replace("'", "''")}',
                    'timestamp', CURRENT_TIMESTAMP()::STRING
                ),
                '{status}'
        """
        ejecutar_consulta(log_query)
    except Exception as e:
        # Usamos st.warning, asumiendo que st (streamlit) está importado
        st.warning(f"No se pudo registrar el log: {e}")

def obtener_usuario_rol():
    """Obtiene el usuario y rol actuales de Snowflake."""
    # st.write("Obteniendo usuario y rol actuales...")
    usuario = ejecutar_consulta("SELECT CURRENT_USER()")[0][0]
    rol = ejecutar_consulta("SELECT CURRENT_ROLE()")[0][0]
    # st.write(f"Usuario: {usuario}, Rol: {rol}")
    return usuario, rol

def filtro_warehouses():
    """Obtiene la lista de warehouses disponibles en Snowflake."""
    # st.write("Obteniendo warehouses disponibles...")
    filtro_warehouses = [w[0] for w in ejecutar_consulta("SHOW WAREHOUSES")] if session else []
    return filtro_warehouses
#     # warehouses = [w[0] for w in ejecutar_consulta(f"USE WAREHOUSE WH_LOAD_{env}")] if session else []

def schema_filter():
    """Obtiene la lista de esquemas disponibles en la base de datos de Snowflake."""
    # st.write("Obteniendo esquemas disponibles en la base de datos ...")
    # return [db[1] for db in ejecutar_consulta(f"SHOW SCHEMAS IN DATABASE DB_LND_{env}")] if session else []
    return [db[1] for db in ejecutar_consulta(f"SHOW SCHEMAS IN DATABASE DB_LND_DES")] if session else []

def obtener_esquemas(show_schemas):
    """Obtiene la lista de esquemas de una base de datos."""
    schemas_result = session.sql(show_schemas).collect()
    if schemas_result:
        schemas_df = pd.DataFrame([row.as_dict() for row in schemas_result])
        return schemas_df['name'].tolist()
    else:
        return []

def obtener_tablas(show_tables):
    """Obtiene la lista de tablas de un esquema."""
    tables_result = session.sql(show_tables).collect()
    if tables_result:
        tables_df = pd.DataFrame([row.as_dict() for row in tables_result])
        return tables_df['name'].tolist()
    else:
        return []

def obtener_columnas(database, schema, table):
    """Obtiene la lista de columnas de una tabla."""
    # st.write(f"Obteniendo columnas para la tabla: {database}.{schema}.{table}")
    return [col[0] for col in ejecutar_consulta(f"DESCRIBE TABLE {database}.{schema}.{table}")] if session else []

# def obtener_datos_tabla(database, schema, table):
#     """Obtiene los datos de una tabla."""
#     # st.write(f"Obteniendo datos de la tabla: {database}.{schema}.{table}")
#     return ejecutar_consulta(f"SELECT * FROM {database}.{schema}.{table}")

def obtener_datos_tabla(database, schema, table, co_table_filter=None, nu_field_position_filter=None):
    """
    Obtiene los datos de una tabla, con soporte para filtros específicos en TB_JSON_TABLE_FLATTEN_FIELD_CONFIG.

    Args:
        database (str): El nombre de la base de datos.
        schema (str): El nombre del esquema.
        table (str): El nombre de la tabla.
        co_table_filter (str, optional): Filtro opcional para la columna CO_TABLE. Defaults to None.
        nu_field_position_filter (int, optional): Filtro opcional para la columna NU_FIELD_POSITION. Defaults to None.

    Returns:
        list: Una lista de tuplas que representan las filas de la tabla, o una lista vacía si hay un error.
    """
    # st.write(f"Obteniendo datos de la tabla: {database}.{schema}.{table}")
    query = f"SELECT * FROM {database}.{schema}.{table}"
    conditions = []

    if table == "TB_JSON_TABLE_FLATTEN_FIELD_CONFIG":
        query = f"SELECT * FROM {database}.{schema}.{table} ORDER BY CO_TABLE, NU_FIELD_POSITION"

    return ejecutar_consulta(query)

def insertar_datos(database, esquema, tabla, valores, accion):
    """Inserta datos en una tabla, ignorando columnas vacías."""
    columnas = []
    valores_insertar = []
    for col, val in valores.items():
        if val is None or str(val).strip() == "" or str(val).lower() == "none":
            continue  
        elif col == "DS_ORDER_FIELDS_ARRAY":
            columnas.append(col)
            valores_insertar.append(f"ARRAY_CONSTRUCT({val})")
        elif col == "DS_UNLOAD_PARTITION_EXPRESSION":
            columnas.append(col)
            valores_insertar.append(f"$$ {val} $$")
        else:
            columnas.append(col)
            valores_insertar.append(f"'{val}'")

    columnas_str = ", ".join(columnas)
    valores_str = ", ".join(valores_insertar)
    query = f"INSERT INTO {database}.{esquema}.{tabla} ({columnas_str}) SELECT {valores_str}"
    
    # AÑADIR: Muestra la query antes de la ejecución 
    st.markdown("### 📝 Query **INSERT** a Ejecutar:")
    st.code(query, language="sql",height="content")
    st.info("La query anterior se registrará y ejecutará.")
    
    try:
        ejecutar_consulta(query)
        usuario, rol = obtener_usuario_rol()
        # 🟢 Log de éxito (SUCCESS)
        log_operacion(usuario, rol, query, accion, "SUCCESS")
        
        st.success(f"Datos para '{accion}' procesados correctamente.")
        return True

    except Exception as e:
        st.error(f"Error al ejecutar la operación de '{accion}': {e}")
        
        usuario, rol = obtener_usuario_rol()
        
        # 🔴 Log de fallo (ERROR)
        log_operacion(usuario, rol, query, accion, "ERROR") 
        
        return False

def actualizar_datos(database, esquema, tabla, set_clause, condicion, accion):
    """Actualiza datos en una tabla."""
    # st.write(f"Actualizando datos en la tabla {database}.{esquema}.{tabla} con condición: {condicion}")
    query = f"UPDATE {database}.{esquema}.{tabla} SET {set_clause} WHERE {condicion}"
    # st.text(f"Ejecutando consulta de actualización: {query}")
    
    st.markdown("### 📝 Query **UPDATE** a Ejecutar:")
    st.code(query, language="sql", height="content") 
    st.info("La query anterior se ejecutará en la base de datos.")
    
    try:
        # Ejecutar la consulta DML (Insert, Update, Delete)
        ejecutar_consulta(query)
        
        usuario, rol = obtener_usuario_rol() 
        
        # 🟢 Log de éxito (SUCCESS)
        log_operacion(usuario, rol, query, accion, "SUCCESS") 
        
        st.success(f"Datos para '{accion}' procesados correctamente.")
        return True

    except Exception as e:
        st.error(f"Error al ejecutar la operación de '{accion}': {e}")
        
        usuario, rol = obtener_usuario_rol()
        
        # 🔴 Log de fallo (ERROR)
        log_operacion(usuario, rol, query, accion, "ERROR") 
        
        return False
        
def borrar_datos(database, schema, table, condition, accion):
    """Borra datos de una tabla."""
    # st.write(f"Borrando datos de la tabla {database}.{schema}.{table} con condición: {condition}")
    query = f"DELETE FROM {database}.{schema}.{table} WHERE {condition}"
    # st.text(f"Ejecutando consulta de borrado: {query}")
    
    st.markdown("### 📝 Query **DELETE** a Ejecutar:")
    st.code(query, language="sql", height="content") 
    st.warning("¡ATENCIÓN! La query anterior eliminará datos de la base de datos.")
    
    try:
        # Ejecutar la consulta DML (Insert, Update, Delete)
        ejecutar_consulta(query)
        
        usuario, rol = obtener_usuario_rol() 
        
        # 🟢 Log de éxito (SUCCESS)
        log_operacion(usuario, rol, query, accion, "SUCCESS") 
        
        st.success(f"Datos para '{accion}' procesados correctamente.")
        return True

    except Exception as e:
        st.error(f"Error al ejecutar la operación de '{accion}': {e}")
        
        usuario, rol = obtener_usuario_rol()
        
        # 🔴 Log de fallo (ERROR)
        log_operacion(usuario, rol, query, accion, "ERROR") 
        
        return False
    
def validar_datos_insercion(nuevo_dato, columnas, tabla_seleccionada="", esquema_seleccionado=""):
    """Valida los datos antes de la inserción, permitiendo campos vacíos y realizando validaciones específicas."""

    # Verifica si al menos un campo tiene datos
    if not any(nuevo_dato.values()):
        st.warning("La fila está completamente vacía. No se insertarán datos.")
        return False  # Indica que la validación falló

    # Validación de campos NOT NULL para la tabla BATCH
    if esquema_seleccionado in ["BATCH", "DATA_TRANSFORM"]:
        not_null_columns_others = [
            "DS_SOURCE_REGEX",
            "CO_TARGET_CATALOG",
            "CO_TARGET_SCHEMA",
            "CO_TARGET_TABLE",
            "DS_EXTERNAL_STAGE",
            "DS_COPY_BOOK_PATH",
            "CO_READ_TYPE",
            "CO_WRITE_TYPE",
            "DS_BEHAVIOUR_ON_ERROR",
            "ID_SOURCE_BATCH",
            "NU_SHEET_INDEX",
            "CO_TYPE",
            "DS_HOST_NAME",
            "DS_USER",
            "DS_PASSWORD_SECRET",
            "CO_POSITION",
            "DS_FIELD_NAME",
            "IS_PK",
            "CO_DATABASE",
            "CO_SCHEMA",
            "CO_TABLE",
            "CO_KEY_TYPE",
            "DS_TIMESTAMP_FIELD_NAME",
            "DS_TIMESTAMP_FIELD_VALUE_EXPR",
            "DS_FIELD_VALUE_EXPR",
            "DS_FIELD_TYPE"
            
        ]
        for col in not_null_columns_others:
            if col in nuevo_dato and (nuevo_dato[col] is None or str(nuevo_dato[col]).strip() == ""):
                st.error(f"El campo '{col}' no puede estar vacío para la tabla BATCH.TB_BATCH_CONFIG.")
                return False

        # VALIDACIÓN DE DUPLICADOS PARA ID_SOURCE_BATCH EN TB_BATCH_CONFIG ***
        if tabla_seleccionada == "TB_BATCH_CONFIG" and "ID_SOURCE_BATCH" in nuevo_dato:
            id_source_batch = str(nuevo_dato["ID_SOURCE_BATCH"]).strip()
            
            # Solo validar si el ID_SOURCE_BATCH tiene un valor (ya verificado como NOT NULL)
            if id_source_batch:
                database_seleccionado = "DB_INGESTION_TOOLS_DES" 
                
                # Consulta SQL para verificar si el ID ya existe
                query_check_id = f"""
                    SELECT COUNT(*) 
                    FROM {database_seleccionado}.{esquema_seleccionado}.{tabla_seleccionada}
                    WHERE ID_SOURCE_BATCH = '{id_source_batch}'
                """
                
                try:
                    # Se utiliza la función existente para ejecutar consultas en Snowflake 
                    resultado = ejecutar_consulta(query_check_id) 
                    
                    # Si el COUNT(*) es mayor que 0, significa que el ID ya existe
                    if resultado and resultado[0][0] > 0:
                        st.error(f"El valor '{id_source_batch}' ya existe en la tabla BATCH.TB_BATCH_CONFIG. Se tiene que aumentar el ID.")
                        return False # La validación falla
                        
                except Exception as e:
                    # En caso de que falle la consulta de verificación (ej. problemas de conexión), se muestra una advertencia.
                    st.warning(f"Advertencia: No se pudo verificar la existencia de ID_SOURCE_BATCH: {e}")
        
    # Validación de campos NOT NULL para la tabla de STREAMING
    if esquema_seleccionado == "STREAMING" and tabla_seleccionada == "TB_STREAMING_TABLE_DETECTION_CONFIG":
        not_null_columns_streaming = [
            "DS_DATABASE_NAME",
            "DS_SCHEMA_NAME",
            "DS_RAW_TABLE_PREFIX",
            "DS_UNLOAD_WAREHOUSE"
        ]
        for col in not_null_columns_streaming:
            if col in nuevo_dato and (nuevo_dato[col] is None or str(nuevo_dato[col]).strip() == ""):
                st.error(f"El campo '{col}' no puede estar vacío para la tabla BATCH.TB_STREAMING_TABLE_DETECTION_CONFIG.")
                return False

    return True  # Indica que la validación fue exitosa

def validar_actualizacion(updated_row, original_row, columnas_tabla, tabla_seleccionada_val, esquema_seleccionado_val):
    """Valida los datos actualizados, permitiendo campos no modificados y verificando NOT NULL."""

    # Validación de campos NOT NULL para la tabla BATCH
    if esquema_seleccionado_val in ["BATCH", "DATA_TRANSFORM"]:
        not_null_columns_others = [
            "DS_SOURCE_REGEX",
            "CO_TARGET_CATALOG",
            "CO_TARGET_SCHEMA",
            "CO_TARGET_TABLE",
            "DS_EXTERNAL_STAGE",
            "DS_COPY_BOOK_PATH",
            "CO_READ_TYPE",
            "CO_WRITE_TYPE",
            "DS_BEHAVIOUR_ON_ERROR",
            "ID_SOURCE_BATCH",
            "NU_SHEET_INDEX",
            "CO_TYPE",
            "DS_HOST_NAME",
            "DS_USER",
            "DS_PASSWORD_SECRET",
            "CO_POSITION",
            "DS_FIELD_NAME",
            "IS_PK",
            "CO_DATABASE",
            "CO_SCHEMA",
            "CO_TABLE",
            "CO_KEY_TYPE",
            "DS_TIMESTAMP_FIELD_NAME",
            "DS_TIMESTAMP_FIELD_VALUE_EXPR",
            "DS_FIELD_VALUE_EXPR",
            "DS_FIELD_TYPE"
            
        ]
        for col in not_null_columns_others:
            if col in updated_row and (updated_row[col] is None or str(updated_row[col]).strip() == ""):
                st.error(f"El campo '{col}' no puede estar vacío para la tabla BATCH.TB_BATCH_CONFIG.")
                return False

    # Validación de campos NOT NULL para la tabla STREAMING
    if esquema_seleccionado_val == "STREAMING":
        if tabla_seleccionada_val == "TB_STREAMING_TABLE_DETECTION_CONFIG":
            not_null_columns_streaming_detection = [
                "DS_DATABASE_NAME",
                "DS_SCHEMA_NAME",
                "DS_RAW_TABLE_PREFIX",
                "DS_UNLOAD_WAREHOUSE",
            ]
            for col in not_null_columns_streaming_detection:
                if col in updated_row and (updated_row[col] is None or str(updated_row[col]).strip() == ""):
                    st.error(f"El campo '{col}' no puede estar vacío para la tabla STREAMING.TB_STREAMING_TABLE_DETECTION_CONFIG.")
                    return False
                    
            # Validación específica para la columna DS_DATABASE_NAME en el esquema STREAMING
            if "DS_DATABASE_NAME" in updated_row and updated_row["DS_DATABASE_NAME"] != original_row.get("DS_DATABASE_NAME"):
                if updated_row["DS_DATABASE_NAME"] != f"DB_LND_{env}":
                    st.error(f"En el esquema STREAMING, la columna 'DS_DATABASE_NAME' solo puede ser modificada al valor 'DB_LND_{env}'.")
                    return False

    return True


tooltips_streaming = {
    "DS_DATABASE_NAME":"NOT NULL: Seleccionar una base de datos",
    "DS_SCHEMA_NAME": "NOT NULL: Seleccionar esquema de la base de datos",
    "DS_ORDER_FIELDS_ARRAY": "ARRAY: Insertar el valor o los valores entre comillas simples: 'GLCHANGETIME', 'TEST'",
    "DS_RAW_TABLE_PREFIX": "NOT NULL",
    "DS_UNLOAD_PARTITION_EXPRESSION": "Insertar valor sin englobarlo entre comillas: Ej. split([\"GLCHANGETIME\"],''.'')[0],''YYYYMMDDHH24MISS''",
    "DS_UNLOAD_WAREHOUSE": "SELECT, NOT NULL: Seleccionar warehouse a insertar",
    "DS_CONSOLIDATION_WAREHOUSE": "SELECT: Seleccionar warehouse a insertar",
    "DS_CONSOLIDATION_SCHEDULE": "Valor predeterminado: 120 MINUTES"
}

tooltips_others = {
    "ID_SOURCE_BATCH": "NUMBER, NOT NULL: Identificador único basado en el autoincremento para cada ingesta batch",
    "CO_DOMAIN": "Dominio de la fuente de datos",
    "DS_SOURCE_REGEX": "NOT NULL: Expresión regular de las fuentes a cargar",
    "DS_SOURCE_TYPE": "Tipo de fuente: TABLE o FILE",
    "CO_TARGET_CATALOG": "NOT NULL: Catálogo destino",
    "CO_TARGET_SCHEMA": "NOT NULL: Esquema destino",
    "CO_TARGET_TABLE": "NOT NULL: Tabla destino",
    "DS_ADL_PATH": "Ruta en Azure Data Lake (se genera automáticamente por defecto)",
    "DS_EXTERNAL_STAGE": "NOT NULL: Stage externo donde se encuentra la fuente",
    "DS_COPY_BOOK_PATH": "NOT NULL: Ruta del Copybook en ADLS (si aplica)",
    "DS_FILE_SEPARATOR": "Separador de columnas (para archivos)",
    "CO_READ_TYPE": "SELECT, NOT NULL: Tipo de lectura: FULL o INCREMENTAL",
    "CO_WRITE_TYPE": "SELECT, NOT NULL: Tipo de escritura en Snowflake: MERGE, CONSOLIDATE, OVERWRITE_TABLE, APPEND",
    "IS_BINARY": "SELECT, BOOL: Indica si el archivo es binario",
    "IS_DUPLICATE_TOLERANT": "SELECT, BOOL: Indica si se toleran duplicados",
    "NU_SKIP_HEADER_LINES": "NUMBER: Número de líneas de encabezado a omitir",
    "NU_SHEET_INDEX": "NOT NULL: Índice de la hoja a cargar",
    "DS_LOAD_WAREHOUSE": "DEFAULT: 'WH_LOAD_{env}' Warehouse para la carga",
    "DS_BEHAVIOUR_ON_ERROR": "NOT NULL: Comportamiento en caso de error: FAIL",
    "IS_LINE_JUMP_ON_DESCRIPTIONS_REPLACED": "SELECT, BOOL: Indica si se reemplazan saltos de línea en descripciones",
    "INCREMENTAL_FIELD": "Campo para la carga incremental",
    "IS_COMPRESSED": "SELECT, BOOL: Indica si el archivo está comprimido",
    "DS_CONSOLIDATION_ORDER_FIELDS": "Campos para ordenar en la consolidación",
    "IS_FIELD_CONTENT_QUOTES": "SELECT, BOOL: Indica si el contenido de los campos está entre comillas",
    "IS_ESCAPE_UNENCLOSED_FIELD": "SELECT, BOOL",
    "DS_FILE_TYPE": "Tipo de archivo",
    "DS_NULL_VALUE": "DEFAULT 'NULL': String específico que evalúa como NULL",
    "CO_TYPE": "SELECT, NOT NULL: Tipo de conexión: HANA, SFTP, POSTGRE, ORACLE o DB2",
    "DS_HOST_NAME": "NOT NULL: Nombre del host",
    "DS_USER": "NOT NULL: Usuario de conexión",
    "DS_PASSWORD_SECRET": "NOT NULL: Nombre del secreto donde se almacena la contraseña del usuario",
    "NU_PORT": "NUMBER: Puerto de conexión",
    "CO_ORA_CONNECTION_TYPE": "SELECT: Tipo de conexión del servidor Oracle: SID o SERVICE",
    "DS_ORA_CONNECTION_VALUE": "Valor de conexión del servidor Oracle: Sería el SID o el nombre del SERVICIO.",
    "CO_SFTP_SSH_VALIDATION": "SELECT: Estado de validación de la clave de host SSH de Sftp: ENABLED o DISABLED.",
    "DS_SFTP_HOST_KEY_FINGERPRINT": "Huella digital de la clave de host Sftp en caso de habilitar la validación de la clave de host SSH.",
    "DS_DB2_DATABASE": "SELECT: Nombre de la base de datos DB2.",
    "DS_DB2_PACKAGE_COLLECTION": "SELECT: Colección de paquetes DB2: NULLID.",
    "DS_DB2_CERTIFICATE_NAME": "VARCHAR: Nombre común del certificado DB2.",
    "DS_POSTGRE_DATABASE": "VARCHAR: Nombre de la base de datos Postgre.",
    "CO_POSITION": "NUMBER, NOT NULL: Posición del campo dentro del archivo/tabla fuente",
    "DS_FIELD_NAME": "NOT NULL: Campo que será parseado",
    "CO_FIRST_CHARACTER": "NUMBER: Posición del primer carácter del campo comenzando desde el carácter 0. Específico para archivos batch",
    "IS_PK": "SELECT, BOOL, NOT NULL: Indicador que señala si un campo es clave primaria de la tabla destino o no",
    "QT_LENGTH": "NUMBER: Longitud del campo",
    "QT_SCALE": "NUMBER: Escala del campo",
    "CO_DATABASE": "NOT NULL: Nombre de la base de datos",
    "CO_SCHEMA": "NOT NULL: Nombre del esquema",
    "CO_TABLE": "NOT NULL: Nombre de la tabla",
    "CO_KEY_TYPE": "VARCHAR, NOT NULL: Tipo de clave",
    "DS_TIMESTAMP_FIELD_NAME": "VARCHAR, NOT NULL: Nombre del campo timestamp",
    "DS_TIMESTAMP_FIELD_VALUE_EXPR": "VARCHAR, NOT NULL: Expresión del valor del campo timestamp",
    "IS_CONFIG_VALID": "BOOL: Indica si la configuración es válida",
    "NU_FIELD_POSITION": "NUMBER: Posición del campo",
    "DS_FIELD_VALUE_EXPR": "VARCHAR, NOT NULL: Expresión del valor del campo",
    "DS_FIELD_TYPE": "VARCHAR, NOT NULL: Tipo del campo",
    "IS_ARRAY": "BOOL: Indica si es un array"
}

tooltips_data_transform={}

def set_pie_de_pagina():
    """Establece el pie de página de la aplicación."""
    current_year = datetime.now().year
    html_string = f"""
        <style>
        .footer {{
            position: fixed;
            bottom: 0;
            left: 0;
            right: 0;
            background-color: #00784e;
            text-align: center;
            padding: 10px;
            font-size: 14px;
            color: #ffffff;
            z-index: 1000;
        }}
        </style>
        <div class="footer">
            © {current_year} - Edición de tablas de configuración | Desarrollado por Equipo Plataforma NAI
        </div>
    """
    st.markdown(html_string, unsafe_allow_html=True)

# Configuración de la página
set_pie_de_pagina()

# Encabezado de la aplicación
title_col, image_col = st.columns([3, 2])
with title_col:
    st.title("Configuración de ingestas y consolidaciones")
    # st.write("Ingesta y actualización de tablas de configuración.")
with image_col:
    st.image(
        "https://www.elcorteingles.es/recursos/informacioncorporativa/img/portal/2017/07/06/el-corte-ingles-triangulo.png",
        width=200
    )

if session:
    # st.write("Sesión activa de Snowflake obtenida exitosamente.")
    warehouses = warehouse
    if warehouses:
        # warehouse_seleccionado = st.selectbox("Selecciona un warehouse", warehouses, index=0)
        # st.write(f"Warehouse seleccionado: {warehouse_seleccionado}")
        database = "DB_INGESTION_TOOLS_DES"
        database_seleccionado = st.selectbox("Base de datos", [database])

        esquemas_filtrados = {
            "BATCH": ["TB_BATCH_CONFIG", "TB_BATCH_CONNECTION_CONFIG", "TB_BATCH_EXCEL_CONFIG", "TB_BATCH_FIELDS_CONFIG"],
            "DATA_BACKUP": ["TB_TABLE_DAILY_BACKUP_CONFIG"],
            "DATA_TRANSFORM": ["TB_ARRAY_TO_TABLE_CONFIG", "TB_JSON_TABLE_FLATTEN_CONFIG", "TB_JSON_TABLE_FLATTEN_FIELD_CONFIG"],
            "STREAMING": ["TB_STREAMING_TABLE_DETECTION_CONFIG"],
        }

        esquema_seleccionado = st.selectbox("Selecciona un esquema", list(esquemas_filtrados.keys()))

        if esquema_seleccionado:
            tablas_filtradas = esquemas_filtrados[esquema_seleccionado]
            tabla_seleccionada = st.selectbox("Selecciona una tabla", tablas_filtradas)

            if tabla_seleccionada:
                opcion = st.radio("Selecciona una acción", ("Actualizar", "Insertar", "Borrar"), index=None)
                datos = obtener_datos_tabla(database_seleccionado, esquema_seleccionado, tabla_seleccionada)
                columnas = obtener_columnas(database_seleccionado, esquema_seleccionado, tabla_seleccionada)

            # Se añade una tabla de previsualización al inicio, eliminando el botón de Visualizar del final del código.

                df_tabla_existente = pd.DataFrame(datos, columns=columnas)
                # Mostrar la tabla solo si no se ha seleccionado ninguna opción
                if opcion is None or opcion == "":
                    st.data_editor(df_tabla_existente, disabled=True, use_container_width=True, hide_index=True)

                if opcion == "Actualizar":
                    st.write("Edita los valores de la tabla:")
                    df_tabla_existente = pd.DataFrame(datos, columns=columnas)
                    for col in df_tabla_existente.columns:
                        if df_tabla_existente[col].dtype == 'bool':
                            df_tabla_existente[col] = df_tabla_existente[col].astype(str)
            
                    st.write("Filas existentes (editables):")
                    st.session_state.df_tabla_original = df_tabla_existente.copy()
            
                    
                    with st.form("actualizar_form"):
                        column_config = {}
            
                        if esquema_seleccionado == "STREAMING":
                            for col in columnas:
                                if col in ["DS_UNLOAD_WAREHOUSE"]:
                                    if env ==  "DES":
                                        column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, ""),
                                        default="WH_UNLOAD_LANDING_DES"
                                        )
                                    elif env ==  "PRE":
                                        column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, ""),
                                        default="WH_UNLOAD_LANDING_PRE"
                                        )
                                    elif env ==  "PRO":
                                        column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, ""),
                                        default="WH_UNLOAD_LANDING_PRO"
                                        )

                                elif col == "DS_CONSOLIDATION_WAREHOUSE":
                                    if env ==  "DES":
                                        column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, ""),
                                        default="WH_CONSOLIDACION_LANDING_DES"
                                        )
                                    elif env ==  "PRE":
                                        column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, ""),
                                        default="WH_CONSOLIDACION_LANDING_PRE"
                                        )
                                    elif env ==  "PRO":
                                        column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, ""),
                                        default="WH_CONSOLIDACION_LANDING_PRO"
                                        )
                                elif col == "IS_ACTIVE":
                                    column_config[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["TRUE", "FALSE"],
                                        help=tooltips_streaming.get(col, ""),
                                        default=df_tabla_existente[col].iloc[0] if not df_tabla_existente.empty else None, # Mostrar valor existente
                                    )
                                elif col == "DS_ORDER_FIELDS_ARRAY":
                                    # Obtén las opciones únicas de la columna existente
                                    opciones_existentes = df_tabla_existente[col].unique().tolist()
                                    # Añade las opciones predefinidas si no están ya presentes
                                    opciones_finales = list(set(opciones_existentes + ['[]']))
            
                                    column_config[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=opciones_finales,
                                        help=tooltips_others.get(col, ""),
                                        default=df_tabla_existente[col].iloc[0] if not df_tabla_existente.empty else None, # Mostrar valor existente
                                    )
                                elif col in ["NU_PARALLEL_UNLOADS", "NU_CONSOLIDATION_TASKS"]:
                                    column_config[col] = st.column_config.NumberColumn(
                                        col,
                                        help=tooltips_streaming.get(col, ""),
                                        min_value=1,
                                        default=df_tabla_existente[col].iloc[0] if not df_tabla_existente.empty else None, # Mostrar valor existente
                                    )
                                else:
                                    column_config[col] = st.column_config.TextColumn(
                                        label=col,
                                        help=tooltips_streaming.get(col, ""),
                                        default=df_tabla_existente[col].iloc[0] if not df_tabla_existente.empty else None, # Mostrar valor existente
                                    )
                        elif esquema_seleccionado in ["BATCH", "DATA_TRANSFORM"]:
                            for col in columnas:
                                if col == "CO_READ_TYPE":
                                    column_config[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["FULL", "INCREMENTAL"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "CO_WRITE_TYPE":
                                    column_config[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["MERGE", "CONSOLIDATE", "OVERWRITE_TABLE", "APPEND", "OVERWRITE_DATE"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "CO_TYPE":
                                    if tabla_seleccionada == "TB_BATCH_CONNECTION_CONFIG":
                                        column_config[col] = st.column_config.SelectboxColumn(
                                            col,
                                            options=["SHAREPOINT", "HANA", "DB2", "API", "ORACLE", "POSTGRE", "SFTP"],
                                            help=tooltips_others.get(col, "")
                                        )
                                    elif tabla_seleccionada == "TB_BATCH_FIELDS_CONFIG":
                                        column_config[col] = st.column_config.SelectboxColumn(
                                            col,
                                            options=["INTEGER", "DATE", "DECIMAL", "NUMBER", "TIMESTAMP_NTZ", "TIMESTAMP", 
                                                     "CHAR", "VARIANT", "TINYINT", "NVARCHAR", "BOOLEAN", "TIME", "VARCHAR"],
                                            help=tooltips_others.get(col, "")
                                        )
                                elif col == "CO_ORA_CONNECTION_TYPE":
                                    column_config[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["SERVICE", "SID"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "CO_SFTP_SSH_VALIDATION":
                                    column_config[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["DISABLED"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "CO_DATABASE":
                                    column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "CO_KEY_TYPE":
                                    column_config[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["CUSTOM", "JSON", "JSON_OR_TEXT", "PK_COLUMN"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "DS_LOAD_WAREHOUSE":
                                    column_config[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=filtro_warehouses(),
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "DS_DB2_DATABASE":
                                    column_config[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["DSP0"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "DS_FILE_TYPE":
                                    column_config[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["CSV", "EXCEL", "PARQUET", "TEXT", "JSON", "MAESTRAS", "BINARY"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "DS_DB2_PACKAGE_COLLECTION":
                                    column_config[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["NULLID"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col in ["IS_BINARY", "IS_DUPLICATE_TOLERANT", "IS_LINE_JUMP_ON_DESCRIPTIONS_REPLACED", 
                                             "IS_COMPRESSED", "IS_FIELD_CONTENT_QUOTES", "IS_ESCAPE_UNENCLOSED_FIELD", "IS_PK", "IS_CONFIG_VALID", "IS_ARRAY"]:
                                    column_config[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["TRUE", "FALSE"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "NU_SKIP_HEADER_LINES":
                                    column_config[col] = st.column_config.NumberColumn(
                                        col,
                                        help=tooltips_others.get(col, ""),
                                        default=0,
                                        min_value=0,
                                    )
                                elif col in ["NU_PORT", "CO_POSITION", "CO_FIRST_CHARACTER", "QT_LENGTH", "QT_SCALE",
                                            "NU_SHEET_INDEX"]:
                                    column_config[col] = st.column_config.NumberColumn(
                                        col,
                                        help=tooltips_others.get(col, ""),
                                    )
                                elif col == "NU_FIELD_POSITION":
                                    column_config[col] = st.column_config.NumberColumn(
                                        col,
                                        help=tooltips_others.get(col, ""),
                                        min_value=0,
                                    )
                                elif col == "ID_SOURCE_BATCH":
                                    column_config[col] = st.column_config.NumberColumn(
                                        col,
                                        help=tooltips_others.get(col, ""),
                                        min_value=0,
                                    )
                                elif col == "DS_SOURCE_TYPE": 
                                    column_config[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options= ["DATA_LAKE_FILE", "SHAREPOINT_FILE", "DB2_TABLE", "API", "HANA_TABLE", "HANA_TABLE_HIST",
                                                  "POSTGRE_TABLE", "SFTP_FILE", "MAESTRAS", "ORACLE_TABLE", "DB_SIL_DES"],
                                        help=tooltips_others.get(col, ""),
                                    )
                                elif col == "DS_NULL_VALUE":
                                    column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "DS_TIMESTAMP_FIELD_NAME":
                                    column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_others.get(col, "")
                                    )
                                else:
                                    column_config[col] = st.column_config.TextColumn(label=col, help=tooltips_others.get(col, ""))
                        else:
                            # Configuración por defecto si el esquema no es STREAMING ni BATCH
                            column_config = {col: st.column_config.TextColumn(label=col) for col in df_tabla_existente.columns}
            
                        editable_row = st.data_editor(
                            st.session_state.df_tabla_original,
                            num_rows="fixed",
                            hide_index=True,
                            use_container_width=True,
                            key="edit_table",
                            column_config=column_config,
                            # disabled=df_tabla_existente.columns.tolist() if esquema_seleccionado == "STREAMING" and "DS_DATABASE_NAME" in df_tabla_existente.columns else [], # Mantener DS_DATABASE_NAME no editable en STREAMING
                        )
                        st.session_state.df_tabla_editado = pd.DataFrame(editable_row)
            
                        col_refresh, col_save = st.columns(2)
                        with col_refresh:
                            if st.form_submit_button("Refrescar Tabla", on_click=lambda: st.session_state.update({'force_refresh_actualizar': True}), use_container_width=True):
                                # Aquí es donde cambiamos el comportamiento del botón Refresh
                                # Recargamos los datos de la tabla seleccionada
                                datos = obtener_datos_tabla(database_seleccionado, esquema_seleccionado, tabla_seleccionada)
                                if datos:
                                    st.session_state.df_tabla_original = pd.DataFrame(datos, columns=columnas)
                                    st.rerun() # Forzamos un rerun para que se actualice el data_editor
                                else:
                                    st.warning("No se pudieron recargar los datos de la tabla.")
                                
                        with col_save:
                            submit_actualizar = st.form_submit_button("Guardar Cambios", use_container_width=True)
            
                        if submit_actualizar:
                            try:
                                df_original = st.session_state.df_tabla_original.copy()
                                df_updated = st.session_state.df_tabla_editado.copy()
        
                                df_diff = df_updated[df_updated.ne(df_original).any(axis=1)]
        
                                if not df_diff.empty:
                                    for index, updated_row in df_diff.iterrows():
                                        original_row = df_original.iloc[index].to_dict()
                                        updated_row_dict = updated_row.to_dict()
        
                                        if validar_actualizacion(updated_row_dict, original_row, columnas, tabla_seleccionada, esquema_seleccionado):
                                            if esquema_seleccionado == "STREAMING":
                                                where_conditions = []
                                                set_clauses_list = [] # Inicializamos la lista para las cláusulas SET
                                                update_values = {col: updated_row_dict[col] for col in columnas if updated_row_dict[col] != original_row[col]}
                                        
                                                for col in columnas:
                                                    original_value = original_row[col]
                                                    updated_value = updated_row_dict.get(col) # Obtener el valor actualizado
                                        
                                                    if col == "DS_ORDER_FIELDS_ARRAY":
                                                        # Lógica para WHERE clause
                                                        if isinstance(original_value, str) and original_value.startswith('[') and original_value.endswith(']'):
                                                            cleaned_brackets = original_value[1:-1].strip()
                                                            elementos = [elem.strip().strip('"') for elem in cleaned_brackets.split(',')]
                                                            original_value_cleaned = "', '".join(elementos)
                                                            where_conditions.append(f"{col} = ARRAY_CONSTRUCT('{original_value_cleaned}')")
                                                        else:
                                                            where_conditions.append(f"{col} = ARRAY_CONSTRUCT('{original_value}')")
                                        
                                                        # Lógica para SET clause (aplicando la misma transformación si hay un valor actualizado)
                                                        if updated_value is not None and updated_value != original_value:
                                                            if isinstance(updated_value, str) and updated_value.startswith('[') and updated_value.endswith(']'):
                                                                cleaned_brackets_updated = updated_value[1:-1].strip()
                                                                elementos_updated = [elem.strip().strip('"') for elem in cleaned_brackets_updated.split(',')]
                                                                updated_value_cleaned = "', '".join(elementos_updated)
                                                                set_clauses_list.append(f"{col} = ARRAY_CONSTRUCT('{updated_value_cleaned}')")
                                                            elif isinstance(updated_value, list):
                                                                quoted_elements = ["'" + item + "'" for item in updated_value]
                                                                set_clauses_list.append(f"{col} = ARRAY_CONSTRUCT({', '.join(quoted_elements)})")
                                                            else:
                                                                set_clauses_list.append(f"{col} = ARRAY_CONSTRUCT('{updated_value}')")
                                        
                                                    elif col == "DS_UNLOAD_PARTITION_EXPRESSION":
                                                        cleaned_value = original_value.replace('""', "'")
                                                        where_conditions.append(f"{col} =  $${original_value}$$ ")
                                                        if updated_value is not None and updated_value != original_value:
                                                            updated_value_escaped = str(updated_value).replace("'", "''")
                                                            set_clauses_list.append(f"{col} = '{updated_value_escaped}'")
                                        
                                                    else:
                                                        where_conditions.append(f"{col} = '{original_value}'")
                                                        if updated_value is not None and updated_value != original_value:
                                                            if col in ["DS_DATABASE_NAME", "DS_SCHEMA_NAME", "DS_RAW_TABLE_PREFIX",
                                                                       "DS_UNLOAD_WAREHOUSE", "DS_CONSOLIDATION_WAREHOUSE",
                                                                       "DS_CONSOLIDATION_SCHEDULE"]:
                                                                set_clauses_list.append(f"{col} = '{updated_value}'")
                                                            else:
                                                                set_clauses_list.append(f"{col} = '{updated_value}'")
                                        
                                                where_clause = " AND ".join(where_conditions)
                                                set_clause = ", ".join(set_clauses_list)
                                        
                                                if set_clause: # Solo llamar a actualizar_datos si hay algo que actualizar
                                                    actualizar_datos(database_seleccionado, esquema_seleccionado, tabla_seleccionada, set_clause, where_clause, opcion)
                                                else:
                                                    st.warning("No hay valores para actualizar.")
                                        
                                            else:
                                                # Lógica para otros esquemas (similar al anterior, adaptando si es necesario)
                                                where_conditions = []
                                                set_clauses_list = []
                                                update_values = {col: updated_row_dict[col] for col in columnas if updated_row_dict[col] != original_row[col]}
                                        
                                                for col in columnas:
                                                    where_conditions.append(f"{col} = '{original_row[col]}'")
                                                    if col in update_values:
                                                        set_clauses_list.append(f"{col} = '{update_values[col]}'")
                                        
                                                where_clause = " AND ".join(where_conditions)
                                                set_clause = ", ".join(set_clauses_list)
                                                if set_clause:
                                                    actualizar_datos(database_seleccionado, esquema_seleccionado, tabla_seleccionada, set_clause, where_clause, opcion)
                                                
                                        else:
                                            st.error(f"Error de validación en la fila con índice {index} (basado en los datos originales). No se guardaron los cambios para esta fila.")
                                            break
                                    # else:
                                    #     st.success("Datos actualizados correctamente (solo filas modificadas)")
                                else:
                                    st.warning("No hay cambios que guardar.")
                            except Exception as e:
                                st.error(f"Ocurrió un error al guardar los cambios: {e}")


                elif opcion == "Insertar":
                    import uuid
                    st.write("Introduce nuevos valores para la tabla:")
                    # if datos:
                    df_tabla_existente = pd.DataFrame(datos, columns=columnas)
                    for col in df_tabla_existente.columns:
                        if df_tabla_existente[col].dtype == 'bool':
                            df_tabla_existente[col] = df_tabla_existente[col].astype(str)
            
                    with st.form("refrescar_tabla_form"):
                        st.write("Filas existentes (solo lectura):")
                        st.data_editor(df_tabla_existente, disabled=True, use_container_width=True, hide_index=True)
    
                        # Every form must have a submit button.
                        submitted = st.form_submit_button("Refrescar Tabla")
                        if submitted:
                            st.session_state["refrescar_tabla"]=True
                        

                    st.session_state.df_nuevas_filas = pd.DataFrame(columns=columnas)
            
            
                    if (database_seleccionado == database and esquema_seleccionado == "STREAMING" and tabla_seleccionada in obtener_tablas(f"SHOW TABLES IN SCHEMA {database_seleccionado}.{esquema_seleccionado}")):
                      
                        with st.form("insert_form_streaming"):
                            st.write("Nuevas filas (editables):")

                            column_config = {}
                            for col in columnas:
                                if col == "DS_DATABASE_NAME":
                                    column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, ""),
                                        default= f"DB_LND_DES"
                                    )
                                elif col == "DS_SCHEMA_NAME":
                                    column_config[col] = st.column_config.SelectboxColumn(
                                    col,
                                    options=schema_filter(),
                                    help=tooltips_streaming["DS_SCHEMA_NAME"]
                                )
                                elif col == "DS_UNLOAD_WAREHOUSE":
                                    if env ==  "DES":
                                        column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, ""),
                                        default="WH_UNLOAD_LANDING_DES"
                                        )
                                    elif env ==  "PRE":
                                        column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, ""),
                                        default="WH_UNLOAD_LANDING_PRE"
                                        )
                                    elif env ==  "PRO":
                                        column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, ""),
                                        default="WH_UNLOAD_LANDING_PRO"
                                        )
                                elif col == "DS_CONSOLIDATION_WAREHOUSE":
                                    if env ==  "DES":
                                        column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, ""),
                                        default="WH_CONSOLIDACION_LANDING_DES"
                                        )
                                    elif env ==  "PRE":
                                        column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, ""),
                                        default="WH_CONSOLIDACION_LANDING_PRE"
                                        )
                                    elif env ==  "PRO":
                                        column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, ""),
                                        default="WH_CONSOLIDACION_LANDING_PRO"
                                        )
                                elif col == "DS_ORDER_FIELDS_ARRAY":
                                    column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, "")
                                    )
                                elif col == "DS_UNLOAD_PARTITION_EXPRESSION":
                                    column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, "")
                                    )
                                elif col == "DS_CONSOLIDATION_SCHEDULE":
                                    if env ==  "DES":
                                        column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, ""),
                                        default="USING CRON 0 0 * * * Europe/Madrid"
                                    )
                                    elif env ==  "PRE":
                                        column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, ""),
                                        default="USING CRON 0 0/12 * * * Europe/Madrid"
                                    )
                                    elif env ==  "PRO":
                                        column_config[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_streaming.get(col, ""),
                                        default="USING CRON 0 0/8 * * * Europe/Madrid"
                                    )
                            # columnas_editor = [col for col in columnas if col != "DS_DATABASE_NAME"]
                            st.session_state.df_nuevas_filas = pd.DataFrame(columns=columnas)
            
                            editable_row_insert = st.data_editor(
                                st.session_state.df_nuevas_filas,
                                num_rows="dynamic",
                                hide_index=True,
                                use_container_width=True,
                                key=st.session_state.get("editor_key", "insert_table_streaming"),
                                column_config=column_config,
                        
                            )
            
                            # Creamos dos botones de envío en columnas separadas para una mejor disposición
                            col1, col2 = st.columns(2)
                    
                            with col1:
                                submitted = st.form_submit_button("Insertar datos", use_container_width=True)
                            
                            with col2:
                                cleared_streaming = st.form_submit_button("Limpiar Editor", use_container_width=True)
                    
                            # La lógica para cada botón se ejecuta al ser presionado
                            if submitted:
                                try:
                                    nuevos_datos = editable_row_insert.to_dict(orient="records")
                                    for nuevo_dato in nuevos_datos:
                                        if any(nuevo_dato.values()):
                                            if "DS_DATABASE_NAME" in columnas:                                                
                                                pass # No necesitamos hacer nada aquí, el valor vendrá del formulario

                                            if validar_datos_insercion(nuevo_dato, columnas, tabla_seleccionada, esquema_seleccionado):
                                                insertar_datos(database_seleccionado, esquema_seleccionado, tabla_seleccionada, nuevo_dato, opcion)
                                            else:
                                                st.warning("Por favor, corrige los errores de validación antes de insertar.")
                                        else:
                                            st.warning("Una o más filas están vacías. No se insertaron filas vacías.")
                                    # st.success("Datos insertados correctamente (filas no vacías).")
                                except Exception as e:
                                    st.error(f"Error al insertar datos: {e}")
                    
                            if cleared_streaming:
                                st.session_state.df_nuevas_filas = pd.DataFrame(columns=columnas)
                                st.session_state.editor_key = f"editor_{uuid.uuid4()}"  # Generar una nueva key
                                st.rerun()
            
                    elif (database_seleccionado == database and esquema_seleccionado in ["BATCH", "DATA_TRANSFORM"] and tabla_seleccionada in obtener_tablas(f"SHOW TABLES IN SCHEMA {database_seleccionado}.{esquema_seleccionado}")):
                        with st.form("insert_form_batch_transform"):
                            st.write("Nuevas filas (editables):")
                            column_config_batch_transform = {}
            
                            for col in columnas:
                                if col == "CO_READ_TYPE":
                                    column_config_batch_transform[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["FULL", "INCREMENTAL"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "CO_WRITE_TYPE":
                                    column_config_batch_transform[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["MERGE", "CONSOLIDATE", "OVERWRITE_TABLE", "APPEND", "OVERWRITE_DATE"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "CO_TYPE":
                                    if tabla_seleccionada == "TB_BATCH_CONNECTION_CONFIG":
                                        column_config_batch_transform[col] = st.column_config.SelectboxColumn(
                                            col,
                                            options=["SHAREPOINT", "HANA", "DB2", "API", "ORACLE", "POSTGRE", "SFTP"],
                                            help=tooltips_others.get(col, "")
                                        )
                                    elif tabla_seleccionada == "TB_BATCH_FIELDS_CONFIG":
                                        column_config_batch_transform[col] = st.column_config.SelectboxColumn(
                                            col,
                                            options=["INTEGER", "DATE", "DECIMAL", "NUMBER", "TIMESTAMP_NTZ", "TIMESTAMP", 
                                                     "CHAR", "VARIANT", "TINYINT", "NVARCHAR", "BOOLEAN", "TIME", "VARCHAR"],
                                            help=tooltips_others.get(col, "")
                                        )
                                elif col == "CO_ORA_CONNECTION_TYPE":
                                    column_config_batch_transform[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["SERVICE", "SID"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "CO_SFTP_SSH_VALIDATION":
                                    column_config_batch_transform[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["DISABLED"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "CO_DATABASE":
                                    column_config_batch_transform[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["DB_LND_DES"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "CO_KEY_TYPE":
                                    column_config_batch_transform[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["CUSTOM", "JSON", "JSON_OR_TEXT", "PK_COLUMN"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "DS_LOAD_WAREHOUSE":
                                    column_config_batch_transform[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=filtro_warehouses(),
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "DS_DB2_DATABASE":
                                    column_config_batch_transform[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["DSP0"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "DS_FILE_TYPE":
                                    column_config_batch_transform[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["CSV", "EXCEL", "PARQUET", "TEXT", "JSON", "MAESTRAS", "BINARY"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "DS_DB2_PACKAGE_COLLECTION":
                                    column_config_batch_transform[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["NULLID"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col in ["IS_BINARY", "IS_DUPLICATE_TOLERANT", "IS_LINE_JUMP_ON_DESCRIPTIONS_REPLACED", 
                                             "IS_COMPRESSED", "IS_FIELD_CONTENT_QUOTES", "IS_ESCAPE_UNENCLOSED_FIELD", "IS_PK", "IS_CONFIG_VALID", "IS_ARRAY"]:
                                    column_config_batch_transform[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options=["TRUE", "FALSE"],
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "NU_SKIP_HEADER_LINES":
                                    column_config_batch_transform[col] = st.column_config.NumberColumn(
                                        col,
                                        help=tooltips_others.get(col, ""),
                                        default=0,
                                        min_value=0,
                                    )
                                elif col in ["NU_PORT", "CO_POSITION", "CO_FIRST_CHARACTER", "QT_LENGTH", "QT_SCALE"]:
                                    column_config_batch_transform[col] = st.column_config.NumberColumn(
                                        col,
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "NU_FIELD_POSITION":
                                    column_config_batch_transform[col] = st.column_config.NumberColumn(
                                        col,
                                        help=tooltips_others.get(col, ""),
                                        min_value=0,
                                    )
                                elif col == "ID_SOURCE_BATCH":
                                    column_config_batch_transform[col] = st.column_config.NumberColumn(
                                        col,
                                        help=tooltips_others.get(col, ""),
                                        min_value=0,
                                    )
                                elif col == "DS_SOURCE_TYPE": 
                                    column_config_batch_transform[col] = st.column_config.SelectboxColumn(
                                        col,
                                        options= ["DATA_LAKE_FILE", "SHAREPOINT_FILE", "DB2_TABLE", "API", "HANA_TABLE", "HANA_TABLE_HIST",
                                                  "POSTGRE_TABLE", "SFTP_FILE", "MAESTRAS", "ORACLE_TABLE", "DB_SIL_DES"],
                                        help=tooltips_others.get(col, ""),
                                    )
                                elif col == "NU_SHEET_INDEX":
                                    column_config_batch_transform[col] = st.column_config.NumberColumn(
                                        col,
                                        help=tooltips_others.get(col, ""),
                                        default=0,
                                        min_value=0
                                    )
                                elif col == "DS_NULL_VALUE":
                                    column_config_batch_transform[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_others.get(col, "")
                                    )
                                elif col == "DS_TIMESTAMP_FIELD_NAME":
                                    column_config_batch_transform[col] = st.column_config.TextColumn(
                                        col,
                                        help=tooltips_others.get(col, "")
                                    )
                                else:
                                    column_config_batch_transform[col] = st.column_config.TextColumn(label=col, help=tooltips_others.get(col, ""))

                                
                            # Initialize the DataFrame with a single row where DS_NULL_VALUE is "NULL"
                                initial_data = {col: [None] * 1 for col in columnas}
                                if tabla_seleccionada == "TB_BATCH_EXCEL_CONFIG" and 'DS_NULL_VALUE' in initial_data:
                                    initial_data['DS_NULL_VALUE'] = ["NULL"] * 1
                                elif tabla_seleccionada == "TB_JSON_TABLE_FLATTEN_CONFIG" and 'DS_TIMESTAMP_FIELD_NAME' in initial_data:
                                    initial_data['DS_TIMESTAMP_FIELD_NAME'] = ["INSERT_TIMESTAMP"] * 1

                                st.session_state.df_nuevas_filas_batch_transform = pd.DataFrame(initial_data)
            
                            editable_row_insert_batch_transform = st.data_editor(
                                st.session_state.df_nuevas_filas_batch_transform,
                                num_rows="dynamic",
                                hide_index=True,
                                use_container_width=True,
                                key=st.session_state.get("editor_key", "insert_table_batch_transform"),
                                column_config=column_config_batch_transform,
                            )
                            
                            # Creamos dos botones de envío en columnas separadas para una mejor disposición
                            col1, col2 = st.columns(2)
                    
                            with col1:
                                submitted_batch_transform = st.form_submit_button("Insertar datos", use_container_width=True)
                            
                            with col2:
                                cleared_batch_transform = st.form_submit_button("Limpiar Editor", use_container_width=True)
                                
                            if submitted_batch_transform:
                                try:
                                    nuevos_datos_batch_transform = editable_row_insert_batch_transform.to_dict(orient="records")
                                    for nuevo_dato in nuevos_datos_batch_transform:
                                        if any(nuevo_dato.values()):
                                            if validar_datos_insercion(nuevo_dato, columnas, tabla_seleccionada, esquema_seleccionado):
                                                insertar_datos(database_seleccionado, esquema_seleccionado, tabla_seleccionada, nuevo_dato, opcion)
                                            else:
                                                st.warning("Por favor, corrige los errores de validación antes de insertar.")
                                        else:
                                            st.warning("Una o más filas están vacías. No se insertaron filas vacías.")
                                    # st.success("Datos insertados correctamente (filas no vacías).")
                                except Exception as e:
                                    st.error(f"Error al insertar datos: {e}")
                                    
                            if cleared_batch_transform:
                                st.session_state.df_nuevas_filas_batch_transform = pd.DataFrame(columns=columnas)
                                st.session_state.editor_key = f"editor_{uuid.uuid4()}"  # Generar una nueva key
                                st.rerun()
                    else:
                        # Lógica para otros esquemas (si es necesario personalizar más)
                        with st.form("insert_form_general"):
                            st.write("Nuevas filas (editables):")
                            editable_row_insert = st.data_editor(
                                st.session_state.df_nuevas_filas,
                                num_rows="dynamic",
                                hide_index=True,
                                use_container_width=True,
                                key=st.session_state.get("editor_key", "insert_table_general"),
                            )
                            
                            # Creamos dos botones de envío en columnas separadas para una mejor disposición
                            col1, col2 = st.columns([1, 0.3])
                    
                            with col1:
                                submitted_general = st.form_submit_button("Insertar datos", use_container_width=True)
                            
                            with col2:
                                cleared_generam = st.form_submit_button("Limpiar Editor", use_container_width=True)
                           
                            if submitted_general:
                                try:
                                    nuevos_datos = editable_row_insert.to_dict(orient="records")
                                    for nuevo_dato in nuevos_datos:
                                        if validar_datos_insercion(nuevo_dato, columnas, tabla_seleccionada, esquema_seleccionado):
                                            insertar_datos(database_seleccionado, esquema_seleccionado, tabla_seleccionada, nuevo_dato, opcion)
                                        else:
                                            st.warning("Por favor, corrige los errores de validación antes de insertar.")
                                    # st.success("Datos insertados correctamente.")
                                except Exception as e:
                                    st.error(f"Error al insertar datos: {e}")
                                    
                            if cleared_general:
                                st.session_state.df_nuevas_filas_general = pd.DataFrame(columns=columnas)
                                st.session_state.editor_key = f"editor_{uuid.uuid4()}"  # Generar una nueva key
                                st.rerun()
                   
                elif opcion == "Borrar":
                    with st.form("borrar_filas"):
                        df_tabla_borrar = pd.DataFrame(datos, columns=columnas)
                        
                        # 1. Bucle para convertir tipos a str (esto está bien)
                        for col in df_tabla_borrar.columns:
                            df_tabla_borrar[col] = df_tabla_borrar[col].astype(str)
                        
                        # 2. Insertar la columna 'Seleccionar' UNA SOLA VEZ, FUERA del bucle
                        df_tabla_borrar.insert(0, 'Seleccionar', False) 
                        
                        # 3. Configurar la columna 'Seleccionar' (también debe estar fuera del bucle)
                        column_config_borrar = {'Seleccionar': st.column_config.CheckboxColumn(label="Seleccionar")}
                        
                        # 4. Bucle para configurar el resto de las columnas
                        for col in columnas:
                            column_config_borrar[col] = st.column_config.Column(label=col)
                        
                        filas_seleccionadas = st.data_editor(
                            df_tabla_borrar,
                            column_config=column_config_borrar,
                            key="borrar_tabla",
                            use_container_width=True,
                            hide_index=True,
                        )

                        # Creamos dos botones de envío en columnas separadas para una mejor disposición
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            borrar_filas = st.form_submit_button("Borrar Filas", use_container_width=True)
                        
                        with col2:
                            refresh_filas = st.form_submit_button(
                                "Refrescar Tabla",
                                on_click=lambda: st.session_state.update({'force_refresh_actualizar': True}), # <-- on_click added to the definition
                                use_container_width=True
                            )
    
                        if borrar_filas:
                            try:
                                filas_a_borrar = filas_seleccionadas[filas_seleccionadas['Seleccionar']]
                                if filas_a_borrar.empty:
                                    st.warning("No se han seleccionado filas para borrar.")
                                else:
                                    for index, row in filas_a_borrar.iterrows():
                                        where_conditions = []
                                        for col in columnas:
                                            original_value = row[col]
                                            if col == "DS_ORDER_FIELDS_ARRAY":
                                                if isinstance(original_value, str) and original_value.startswith('[') and original_value.endswith(']'):
                                                    cleaned_brackets = original_value[1:-1].strip()
                                                    elementos = [elem.strip().strip('"') for elem in cleaned_brackets.split(',')]
                                                    original_value_cleaned = "', '".join(elementos)
                                                    where_conditions.append(f"{col} = ARRAY_CONSTRUCT('{original_value_cleaned}')")
                                                else:
                                                    where_conditions.append(f"{col} = ARRAY_CONSTRUCT('{original_value}')")
                                            elif col == "DS_UNLOAD_PARTITION_EXPRESSION":
                                                cleaned_value = original_value.replace('""', "'")
                                                where_conditions.append(f"{col} = $${cleaned_value}$$")
                                            else:
                                                where_conditions.append(f"{col} = '{original_value}'")
                
                                        condition = " AND ".join(where_conditions)
                                        borrar_datos(database_seleccionado, esquema_seleccionado, tabla_seleccionada, condition, opcion)
                                    st.success("Filas seleccionadas borradas correctamente.")
                
                            except Exception as e:
                                st.error(f"Error al borrar filas: {e}")
                                
                        if refresh_filas:
                                # Aquí es donde cambiamos el comportamiento del botón Refresh
                                # Recargamos los datos de la tabla seleccionada
                                datos = obtener_datos_tabla(database_seleccionado, esquema_seleccionado, tabla_seleccionada)
                                if datos:
                                    st.session_state.df_tabla_original = pd.DataFrame(datos, columns=columnas)
                                    st.rerun() # Forzamos un rerun para que se actualice el data_editor
                                else:
                                    st.warning("No se pudieron recargar los datos de la tabla.")
                
                # elif opcion == "Visualizar":
            
                    # df_tabla_existente = pd.DataFrame(datos, columns=columnas)
                    # st.data_editor(df_tabla_existente, disabled=True, hide_index=True)
            else:
                st.info("Selecciona una tabla para continuar.")
        else:
            st.info("Selecciona un esquema para continuar.")
    else:
        st.error("No se encontraron warehouses disponibles.")
else:
    st.error("No se pudo obtener la sesión de Snowflake.")