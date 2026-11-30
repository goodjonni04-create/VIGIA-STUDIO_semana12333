# Conectar VIGÍA a una base de datos real (Supabase, gratis)

Esto hace que las cuentas (clientes y empleados) dejen de guardarse solo en
cada celular/PC, y pasen a vivir de verdad en la nube — con contraseñas
manejadas de forma segura por Supabase (no las tocamos nosotros).

**Si no haces nada de esto, la app sigue funcionando exactamente igual que
hasta ahora** (cuentas guardadas solo en el dispositivo). Nada se rompe.

## Qué queda en la nube y qué sigue local (por ahora)

- **En la nube (Supabase):** cuentas, contraseñas, nombre, DNI, teléfono,
  rol (cliente/empleado), si activó verificación en dos pasos, si verificó
  su identidad.
- **Sigue local (en cada dispositivo), por ahora:** vehículos, agenda de
  mantenimiento, documentos, checklists, grabaciones (clips). Esto significa
  que, por ejemplo, un empleado va a ver la cuenta real de un cliente desde
  cualquier dispositivo, pero solo va a ver sus vehículos/agenda si ese
  cliente los cargó desde el mismo dispositivo donde el empleado está
  mirando. Mover también esto a la nube es un siguiente paso aparte —
  avísame cuando lo quieras y seguimos con eso.

---

## Paso 1 — Crea tu proyecto gratis en Supabase

1. Entra a https://supabase.com y crea una cuenta (gratis, con GitHub o
   correo).
2. Dale "New Project". Ponle un nombre (ej. "vigia"), una contraseña para
   la base de datos (guárdala, no hace falta usarla en el código) y elige
   la región más cercana (ej. "South America (São Paulo)").
3. Espera 1-2 minutos mientras Supabase prepara tu proyecto.

## Paso 2 — Crea la tabla de perfiles (copiar y pegar)

1. Dentro de tu proyecto, en el menú de la izquierda, entra a **SQL
   Editor**.
2. Dale "New query".
3. Copia **todo** este bloque y pégalo ahí:

```sql
create table public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  nombre text,
  email text,
  telefono text,
  dni text,
  rol text not null default 'cliente' check (rol in ('cliente','empleado')),
  creado timestamptz default now(),
  ultimo_acceso timestamptz default now(),
  dni_verificado boolean default false,
  dos_pasos boolean default false
);

alter table public.profiles enable row level security;

create policy "Ver mi propio perfil" on public.profiles
  for select using (auth.uid() = id);

create policy "Editar mi propio perfil" on public.profiles
  for update using (auth.uid() = id);

create policy "Empleados ven todos los perfiles" on public.profiles
  for select using (
    exists (select 1 from public.profiles p where p.id = auth.uid() and p.rol = 'empleado')
  );

create policy "Empleados pueden borrar cuentas" on public.profiles
  for delete using (
    exists (select 1 from public.profiles p where p.id = auth.uid() and p.rol = 'empleado')
  );

create or replace function public.handle_new_user()
returns trigger
language plpgsql
security definer set search_path = public
as $$
begin
  insert into public.profiles (id, nombre, email, telefono, dni, rol, dos_pasos)
  values (
    new.id,
    coalesce(new.raw_user_meta_data->>'nombre', ''),
    new.email,
    coalesce(new.raw_user_meta_data->>'telefono', ''),
    coalesce(new.raw_user_meta_data->>'dni', ''),
    coalesce(new.raw_user_meta_data->>'rol', 'cliente'),
    coalesce((new.raw_user_meta_data->>'dos_pasos')::boolean, false)
  );
  return new;
end;
$$;

create trigger on_auth_user_created
  after insert on auth.users
  for each row execute function public.handle_new_user();
```

4. Dale al botón ▶ "Run" (o Ctrl+Enter). Debería decir "Success. No rows
   returned" — eso es lo esperado, significa que creó todo bien.

**Qué hace este bloque, en simple:** crea la "ficha" de cada cuenta
(`profiles`), las reglas de quién puede ver o editar qué (`policy` = "solo
tú ves tu propia ficha, y los empleados ven todas"), y un disparador
automático que llena esa ficha solita cada vez que alguien se registra.

## Paso 3 — Apaga la confirmación por correo de Supabase (usamos la nuestra)

VIGÍA ya tiene su propia verificación en dos pasos (la que armamos con
EmailJS). Para que no se mezcle con la de Supabase:

1. En el menú izquierdo: **Authentication → Providers → Email**.
2. Busca la opción **"Confirm email"** y apágala (déjala en OFF).
3. Guarda.

## Paso 4 — Copia tus 2 datos de conexión

1. Menú izquierdo: **Project Settings → API**.
2. Copia el valor de **"Project URL"**.
3. Copia el valor de **"anon public"** (dentro de "Project API keys").

## Paso 5 — Pégalos en el proyecto

Abre `src/lib/config.js` y reemplaza estas 2 líneas:

```js
export const SUPABASE_URL = 'https://tuproyecto.supabase.co'
export const SUPABASE_ANON_KEY = 'la-clave-anon-que-copiaste'
```

Guarda, y corre de nuevo `npm run dev` (o vuelve a compilar si ya estaba
corriendo). Desde ese momento, crear una cuenta nueva la guarda de verdad
en Supabase — puedes confirmarlo en **Authentication → Users** y en
**Table Editor → profiles** dentro de tu proyecto de Supabase.

## Nota sobre las cuentas que ya tenías (antes de este cambio)

Las cuentas creadas en modo local (antes de configurar Supabase) **no se
mueven solas** a la nube — quedan donde estaban. Si quieres, las vuelves a
crear ya en modo Supabase, o seguimos y armamos un "migrador" que las suba
automáticamente la primera vez que alguien entre — dímelo si lo necesitas.
