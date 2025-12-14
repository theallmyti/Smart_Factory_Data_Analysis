-- FIX FOR INFINITE RECURSION ERROR
-- Run this in your Supabase SQL Editor

-- 1. Drop the problematic policies that cause the loop
DROP POLICY IF EXISTS "Admin can view all users" ON public.users;
DROP POLICY IF EXISTS "Admin can update all users" ON public.users;
DROP POLICY IF EXISTS "Admin can delete users" ON public.users;

-- 2. Create a secure "Security Definer" function
-- This function runs with elevated privileges to check the role, 
-- avoiding the RLS loop.
CREATE OR REPLACE FUNCTION public.is_admin()
RETURNS BOOLEAN AS $$
  SELECT EXISTS (
    SELECT 1 FROM public.users
    WHERE id = auth.uid() AND role = 'Admin'
  );
$$ LANGUAGE sql SECURITY DEFINER;

-- 3. Re-create the policies using the safe function
CREATE POLICY "Admin can view all users" ON public.users
FOR SELECT USING ( public.is_admin() );

CREATE POLICY "Admin can update all users" ON public.users
FOR UPDATE USING ( public.is_admin() );

CREATE POLICY "Admin can delete users" ON public.users
FOR DELETE USING ( public.is_admin() );

-- 4. Ensure basic "View Own Profile" policy exists (if not already)
-- This allows you to see your OWN name/details.
DROP POLICY IF EXISTS "Users can view own profile" ON public.users;
CREATE POLICY "Users can view own profile" ON public.users
FOR SELECT USING ( auth.uid() = id OR email = auth.email() );
-- Note: Added "email check" just in case IDs don't match.
