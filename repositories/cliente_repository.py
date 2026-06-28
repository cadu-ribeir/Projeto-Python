from core.database import get_connection


class ClienteRepository:

    def listar(self):
        with get_connection() as conn:
            with conn.cursor() as cur:

                cur.execute("""
                    SELECT
                        id,
                        nome,
                        email,
                        telefone
                    FROM clientes
                    ORDER BY nome
                """)

                return cur.fetchall()


    def buscar_por_id(self, cliente_id):

        with get_connection() as conn:
            with conn.cursor() as cur:

                cur.execute("""
                    SELECT
                        id,
                        nome,
                        email,
                        telefone
                    FROM clientes
                    WHERE id = %s
                """, (cliente_id,))

                return cur.fetchone()


    def inserir(self, nome, email, telefone):

        with get_connection() as conn:
            with conn.cursor() as cur:

                cur.execute("""
                    INSERT INTO clientes
                    (
                        nome,
                        email,
                        telefone
                    )
                    VALUES
                    (
                        %s,
                        %s,
                        %s
                    )
                    RETURNING id
                """, (nome, email, telefone))

                cliente = cur.fetchone()

                conn.commit()

                return cliente[0]