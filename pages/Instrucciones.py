import streamlit as st

def mostrar_manual():
    st.title("📘 Manual de Usuario")
    
    st.header("📌 Selección de Warehouse y Base de Datos")
    st.markdown("""
    1. Selecciona un `warehouse` disponible.
    2. Selecciona una `base de datos`.
    3. Selecciona un `esquema` dentro de la base de datos.
    4. Selecciona una `tabla` dentro del esquema.
    5. Se mostrará una vista previa de los datos actuales de la tabla.
    """)
    
    st.header("🔄 Actualización de Datos")
    st.markdown("""
    1. Selecciona la opción **Actualizar**.
    2. Indica la fila que deseas modificar.
    3. Introduce los nuevos valores para las columnas.
    4. Haz clic en **Actualizar datos** para aplicar los cambios.
    """)
    
    st.header("➕ Inserción de Datos")
    st.markdown("""
    1. Selecciona la opción **Insertar**.
    2. Introduce los valores para las columnas de la tabla.
    3. Haz clic en **Insertar datos** para agregar una nueva fila.
    """)
    
    st.header("🔧 Inserción de Campos Especiales")
    st.markdown("""
    Al insertar datos en la base de datos `DB_INGESTION_TOOLS_DES`, esquema `STREAMING`, considera los siguientes campos especiales:
    - **DS_DATABASE_NAME**: Seleccionar de la lista de bases de datos disponibles.
    - **DS_SCHEMA_NAME**: Seleccionar de los esquemas disponibles en la base de datos seleccionada.
    - **DS_UNLOAD_WAREHOUSE** y **DS_CONSOLIDATION_WAREHOUSE**: Seleccionar de la lista de warehouses disponibles.
    - **DS_ORDER_FIELDS_ARRAY**: Ingresar como una lista separada por comas (ej. `'GLCHANGETIME', 'TEST'`), que se transformará en un array con `ARRAY_CONSTRUCT`.
    - **DS_UNLOAD_PARTITION_EXPRESSION**: Ingresar como una expresión en SQL sin comillas, almacenada con la sintaxis `$$ expresión $$`.
    """)
    
    st.code("""
    INSERT INTO DB_INGESTION_TOOLS_DES.STREAMING.TB_STREAMING_TABLE_DETECTION_CONFIG
        SELECT 
        'DB_LND_DES',
        'SAP_DG_GLUE',
        'GLUE_',
        ARRAY_CONSTRUCT('GLCHANGETIME'),
        $$split(GLCHANGETIME,'.')[0],'YYYYMMDDHH24MISS'$$,
        'WH_USNPGLUE_DES',
        'WH_SNPGLUE_DES',
        '120 MINUTES';
    """, language='sql')
    
    st.header("📝 Registro de Operaciones")
    st.markdown("""
    Cada operación de inserción o actualización se registra en la tabla de logs `DB_INGESTION_TOOLS_DES.LOGS.LOGS_TABLE`, incluyendo:
    - Nombre de usuario
    - Rol de usuario
    - Consulta ejecutada
    """)
    
    st.header("⚠️ Notas")
    st.markdown("""
    - Si la tabla seleccionada no tiene una columna índice, se agregará temporalmente para permitir la actualización de filas específicas.
    - Revisar los permisos en Snowflake para asegurar acceso a las bases de datos y esquemas necesarios.
    """)
    
    st.header("© Licencia")
    st.markdown("""
    Este proyecto es de uso interno y está desarrollado por el equipo de Plataforma NAI.
    """)

if __name__ == "__main__":
    mostrar_manual()
