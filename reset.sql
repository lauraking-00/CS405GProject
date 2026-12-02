-- CS405G Project: Creating a database to help a middle school manage its after-school club activities 

/*
Group Members: Laura King, Kaitlyn Harrington, Aayusha Kandel, Chen Jiang
File Author(s): Laura King
Date Created: 12/01/2026
Date Last Changed: 12/02/2026
Purpose: To allow for a clean reset of tables and views
*/

-- Delete all views if they exist
drop view if exists ClassroomReservations;

-- Delete all tables if they exist
drop table if exists Student;
drop table if exists Memberships;
drop table if exists Clubs;
drop table if exists Events;
drop table if exists Meetings;
drop table if exists FieldTripEvents;
drop table if exists Faculty;
