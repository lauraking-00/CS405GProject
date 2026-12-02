-- CS405G Project: Creating a database to help a middle school manage its after-school club activities 

/*
Group Members: Laura King, Kaitlyn Harrington, Aayusha Kandel, Chen Jiang
File Author(s): Laura King
Date Created: 12/01/2026
Date Last Changed: 12/02/2026

Purpose: To create a database for our CS405G project. 
	 It should store: 
		Clubs and their scheduled meetings (date, time, description, classroom) / field-trip events (date, time, description)
		Faculty members and the clubs they advise
		Students and their club memberships
	 This file also adds a base set of data to the database for us to work off of.

Sources: 
	
*/

-- Create Tables

-- Delete Later
drop view if exists ClassroomReservations;
drop table if exists FieldTripEvents;
drop table if exists Meetings;
drop table if exists Events;
drop table if exists Memberships;
drop table if exists Clubs;
drop table if exists Faculty;
drop table if exists Student;

create table Student (
	ID int primary key,
	name varchar(100) not null,
	grade int not null
);

create table Faculty (
	ID int primary key,
	name varchar(100) not null
);

create table Clubs (
	name varchar(100),
	faculty_ID int not null,
	year int,
	primary key (name, year),
	constraint fk_Clubs_faculty_ID
		foreign key (faculty_ID)
		references Faculty(ID)
);

create table Memberships (
	club_name varchar(100),
	student_ID int,
	year int,
	primary key (club_name, student_ID, year),
	constraint fk_Memberships_Clubs
		foreign key (club_name, year)
		references Clubs(name, year),
	constraint fk_Memberships_student_ID
		foreign key (student_ID)
		references Student(ID)
);

create table Events (
	name varchar(100),
	date date,
	start_time time,
	end_time time not null,
	Description varchar(500) not null,
	primary key (name, date, start_time),
	constraint ck_Events_time
		check (end_time > start_time),
	constraint fk_Events_name
		foreign key (name)
		references Clubs(name)
);

create table Meetings (
	name varchar(100),
	date date,
	start_time time,
	classroom varchar(50) not null,
	primary key (name, date, start_time),
	constraint fk_Meetings_Events
		foreign key (name, date, start_time)
		references Events(name, date, start_time)
);

create table FieldTripEvents (
	name varchar(100),
	date date,
	start_time time,
	location varchar(200) not null,
	primary key (name, date, start_time),
	constraint fk_FieldTripEvents_Events
		foreign key (name, date, start_time)
		references Events(name, date, start_time)
);


-- Create trigger to prevent clubs from scheduling overlapping events
delimiter //
create trigger trigger_Events_insert
before insert on Events
for each row
begin
	if exists (
		select *
		from Events e
		where e.name = new.name
		and e.date = new.date
		and new.start_time < e.end_time
		and new.end_time > e.start_time
	) then
		signal sqlstate '45000' set message_text = 'Club already has an event scheduled during this time';
	end if;
end//
delimiter ;

-- Create view to combine classroom reservations from Meetings and FieldTripEvents to simplify classroom conflict detection.
create algorithm=temptable
view ClassroomReservations as
select name, date, start_time, concat('Classroom ', classroom) as classroom
from Meetings
union
select name, date, start_time, location as classroom
from FieldTripEvents
where location like 'Classroom %';

-- Create trigger to prevent invalid updates to existing events
delimiter //
create trigger trigger_Events_update
before update on Events
for each row
begin
	if exists (
		select *
		from Events e
		where e.name = new.name
		and e.date = new.date
		and new.start_time < e.end_time
		and new.end_time > e.start_time
		and not (
			e.name = old.name
			and e.date = old.date
			and e.start_time = old.start_time
		)
	) then
		signal sqlstate '45000' set message_text = 'Club already has an event scheduled during this time';
	end if;

	if exists (
		select *
		from ClassroomReservations r1, ClassroomReservations r2, Events e
		where r1.classroom = r2.classroom
		and r2.name = e.name
		and r2.date = e.date
		and r2.start_time = e.start_time
		and r1.name = old.name
		and r1.date = old.date
		and r1.start_time = old.start_time
		and r2.date = new.date
		and new.start_time < e.end_time
		and new.end_time > e.start_time
		and r2.name != new.name
	) then
		signal sqlstate '45000' set message_text = 'Classroom is already reserved during this time';
	end if;
end//
delimiter ;

-- Prevent overlapping classroom reservations for meetings
delimiter //
create trigger trigger_Meetings_insert
before insert on Meetings
for each row
begin
	if exists (
		select *
		from ClassroomReservations r, Events e, Events n
		where r.name = e.name
		and r.date = e.date
		and r.start_time = e.start_time
		and n.name = new.name
		and n.date = new.date
		and n.start_time = new.start_time
		and r.classroom = concat('Classroom ', new.classroom)
		and r.date = new.date
		and r.name != new.name
		and n.start_time < e.end_time
		and n.end_time > e.start_time
	) then
		signal sqlstate '45000' set message_text = 'Classroom is already reserved during this time';
	end if;
end//
delimiter ;

delimiter //
create trigger trigger_Meetings_update
before update on Meetings
for each row
begin
	if exists (
		select *
		from ClassroomReservations r, Events e, Events n
		where r.name = e.name
		and r.date = e.date
		and r.start_time = e.start_time
		and n.name = new.name
		and n.date = new.date
		and n.start_time = new.start_time
		and r.classroom = concat('Classroom ', new.classroom)
		and r.date = new.date
		and r.name != new.name
		and n.start_time < e.end_time
		and n.end_time > e.start_time
		and not (
			r.name = old.name
			and r.date = old.date
			and r.start_time = old.start_time
		)
	) then
		signal sqlstate '45000' set message_text = 'Classroom is already reserved during this time';
	end if;
end//
delimiter ;

-- Prevent overlapping classroom reservations for field trip events
delimiter //
create trigger trigger_FieldTripEvents_insert
before insert on FieldTripEvents
for each row
begin
	if new.location like 'Classroom %' then
		if exists (
			select *
			from ClassroomReservations r, Events e, Events n
			where r.name = e.name
			and r.date = e.date
			and r.start_time = e.start_time
			and n.name = new.name
			and n.date = new.date
			and n.start_time = new.start_time
			and r.classroom = new.location
			and r.date = new.date
			and r.name != new.name
			and n.start_time < e.end_time
			and n.end_time > e.start_time
		) then
			signal sqlstate '45000' set message_text = 'Classroom is already reserved during this time';
		end if;
	end if;
end//
delimiter ;

delimiter //
create trigger trigger_FieldTripEvents_update
before update on FieldTripEvents
for each row
begin
	if new.location like 'Classroom %' then
		if exists (
			select *
			from ClassroomReservations r, Events e, Events n
			where r.name = e.name
			and r.date = e.date
			and r.start_time = e.start_time
			and n.name = new.name
			and n.date = new.date
			and n.start_time = new.start_time
			and r.classroom = new.location
			and r.date = new.date
			and r.name != new.name
			and n.start_time < e.end_time
			and n.end_time > e.start_time
			and not (
				r.name = old.name
				and r.date = old.date
				and r.start_time = old.start_time
			)
		) then
			signal sqlstate '45000' set message_text = 'Classroom is already reserved during this time';
		end if;
	end if;
end//
delimiter ;

/*
The following are commands to add sample data to the database. 

These are the items/situations represented:
1) A 7th grade student named "Sarah Smith" with an ID number of 111222333 who is a member of the chess club.
2) An 8th grade studnet named "John Backpack" with an ID number 111222300 who has been a member of the chess club 5th, 6th, 7th, and 8th grade, was a member of the German club in 5th grade, and is now a member of the disc golf club.
3) A 5th grade student named "Susan Williams" with an ID number of 111222499 who is not a member of any clubs. 
4) A faculty member named "Jackie Tiles" with an ID number of 555999000 who does not adivse any clubs.
5) A faculty member named "William Duplo" with an ID number of 555999011 who is the advisor of both the chess club and the disc golf club.
6) A faculty member named "William Duplo" with an ID number of 555999560 who is the advisor of the German club. (Yes, this is designed to have a faculty member with the same name as another.)
7) The chess club has a meeting on 12/20/2026 in classroom 506 that starts at 3 PM and ends at 4 PM.
8) The chess club has an event on 12/22/2026 in classroom 100 that starts at 3 PM and ends at 5 PM. The event is a chess tournament.
9) The German club has a meeting on 12/20/2026 in classroom 456 that starts at 3 PM and ends at 4 PM.
10) The disc golf club has an event on 12/20/2026 in classroom 506 that starts at 4 PM and ends at 5 PM. The event is an informational session about disc golf rules.
11) The chess club was advised by faculty member 555999560 in 2025 but is now advised by faculty member 555999011 in 2026.
12) The chess club had a meeting on 12/20/2025 in classroom 506 that started at 3 PM and ended at 4 PM.
13) The German club has a field-trip event on 12/23/2026 at a German restaurant that starts at 3 PM and ends at 5 PM.
14) The school has an art club that is advised by faculty member 555999560 but does not currently have any student members.
15) The chess club was advised by faculty member 555999011 in 2023 and 2024, and the German club was advised by faculty member 555999560 in 2023. 

My hope is that this covers all edges cases. 
*/

-- Add the students
insert into Student values (111222333, 'Sarah Smith', 7);
insert into Student values (111222300, 'John Backpack', 8);
insert into Student values (111222499, 'Susan Williams', 5);


-- Add the faculty
insert into Faculty values (555999000, 'Jackie Tiles');
insert into Faculty values (555999011, 'William Duplo');
insert into Faculty values (555999560, 'William Duplo');


-- Add the clubs
insert into Clubs values ('Chess', 555999011, 2026);
insert into Clubs values ('German', 555999560, 2026);
insert into Clubs values ('Disc Golf', 555999011, 2026);
insert into Clubs values ('Art', 555999560, 2026);
insert into Clubs values ('Chess', 555999011, 2023);
insert into Clubs values ('Chess', 555999011, 2024);
insert into Clubs values ('Chess', 555999560, 2025);
insert into Clubs values ('German', 555999560, 2023);


-- Add the club memberships

-- Sarah Smith
insert into Memberships values ('Chess', 111222333, 2026);

-- John Backpack
insert into Memberships values ('Chess', 111222300, 2023);
insert into Memberships values ('Chess', 111222300, 2024);
insert into Memberships values ('Chess', 111222300, 2025);
insert into Memberships values ('Chess', 111222300, 2026);
insert into Memberships values ('German', 111222300, 2023);
insert into Memberships values ('Disc Golf', 111222300, 2026);


-- Add the events
insert into Events values ('Chess', '2026-12-20', '15:00:00', '16:00:00', 'Regular chess club meeting');
insert into Events values ('Chess', '2026-12-22', '15:00:00', '17:00:00', 'Chess tournament');
insert into Events values ('German', '2026-12-20', '15:00:00', '16:00:00', 'Regular German club meeting');
insert into Events values ('Disc Golf', '2026-12-20', '16:00:00', '17:00:00', 'Informational session about disc golf rules');
insert into Events values ('Chess', '2025-12-20', '15:00:00', '16:00:00', 'Regular chess club meeting');
insert into Events values ('German', '2026-12-23', '15:00:00', '17:00:00', 'Field trip to a German restaurant');


-- Add the meetings
insert into Meetings values ('Chess', '2026-12-20', '15:00:00', '506');
insert into Meetings values ('German', '2026-12-20', '15:00:00', '456');
insert into Meetings values ('Chess', '2025-12-20', '15:00:00', '506');


-- Add the field trip events
insert into FieldTripEvents values ('Chess', '2026-12-22', '15:00:00', 'Classroom 100');
insert into FieldTripEvents values ('Disc Golf', '2026-12-20', '16:00:00', 'Classroom 506');
insert into FieldTripEvents values ('German', '2026-12-23', '15:00:00', 'German restaurant');