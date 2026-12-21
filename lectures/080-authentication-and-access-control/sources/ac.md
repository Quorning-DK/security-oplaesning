# ac.pdf

> Raw text extracted from `ac.pdf` (28 pages). Images/diagrams are not included; if a page looks empty it was mostly a picture.


## Page 1

```text
                                        CHAPTER

Access Control
  4.1   Access Control Principles
             Access Control Context
             Access Control Policies
  4.2   Subjects, Objects, and Access Rights

  4.3   Discretionary Access Control
              An Access Control Model
              Protection Domains
  4.4   Example: Unix File Access Control
            Traditional UNIX File Access Control
            Access Control Lists in UNIX
  4.5   Role-Based Access Control
             RBAC Reference Models
  4.6   Attribute-Based Access Control
              Attributes
              ABAC Logical Architecture
              ABAC Policies
  4.7   Identity, Credential, and Access Management
              Identity Management
              Credential Management
              Access Management
              Identity Federation
  4.8   Trust Frameworks
              Traditional Identity Exchange Approach
              Open Identity Trust Framework
  4.9   Case Study: RBAC System for a Bank

  4.10 Key Terms, Review Questions, and Problems




                                                       127
```

## Page 2

```text
128   CHAPTER 4 / ACCESS CONTROL


        LEARNING OBJECTIVES
        After studying this chapter, you should be able to:
        ◆ Explain how access control fits into the broader context that includes
          authentication, authorization, and audit.
        ◆ Define the three major categories of access control policies.
        ◆ Distinguish among subjects, objects, and access rights.
        ◆ Describe the UNIX file access control model.
        ◆ Discuss the principal concepts of role-based access control.
        ◆ Summarize the RBAC model.
        ◆ Discuss the principal concepts of attribute-based access control.
        ◆ Explain the identity, credential, and access management model.
        ◆ Understand the concept of identity federation and its relationship to a trust
          framework.


       Two definitions of access control are useful in understanding its scope.
         1. NISTIR 7298 (Glossary of Key Information Security Terms, May 2013), defines
            access control as the process of granting or denying specific requests to: (1)
            obtain and use information and related information processing services; and
            (2) enter specific physical facilities.
         2. RFC 4949, Internet Security Glossary, defines access control as a process by
            which use of system resources is regulated according to a security policy and
            is permitted only by authorized entities (users, programs, processes, or other
            systems) according to that policy.
              We can view access control as a central element of computer security. The prin-
       cipal objectives of computer security are to prevent unauthorized users from gaining
       access to resources, to prevent legitimate users from accessing resources in an unau-
       thorized manner, and to enable legitimate users to access resources in an authorized
       manner. Table 4.1, from NIST SP 800-171 (Protecting Controlled Unclassified Infor-
       mation in Nonfederal Information Systems and Organizations, August 2016), provides
       a useful list of security requirements for access control services.
              We begin this chapter with an overview of some important concepts. Next
       we look at three widely used techniques for implementing access control policies.
       We then turn to a broader perspective of the overall management of access control
       using identity, credentials, and attributes. Finally, the concept of a trust framework
       is introduced.


 4.1 ACCESS CONTROL PRINCIPLES

       In a broad sense, all of computer security is concerned with access control. Indeed,
       RFC 4949 defines computer security as follows: measures that implement and assure
       security services in a computer system, particularly those that assure access control
```

## Page 3

```text
130   CHAPTER 4 / ACCESS CONTROL




                                                           Authorization
                                                             database



      Security administrator

                                          Authentication                Access control




                                                              Access
                               Authentication
                                                              control
                                 function
                                                             function



          User
                                                                                         System resources




                                                               Auditing




Figure 4.1 Relationship Among Access Control and Other Security Functions
Source: Based on [SAND94].



             • Authorization: The granting of a right or permission to a system entity to access
               a system resource. This function determines who is trusted for a given purpose.
             • Audit: An independent review and examination of system records and activi-
               ties in order to test for adequacy of system controls, to ensure compliance with
               established policy and operational procedures, to detect breaches in security,
               and to recommend any indicated changes in control, policy, and procedures.
               An access control mechanism mediates between a user (or a process executing
        on behalf of a user) and system resources, such as applications, operating systems,
        firewalls, routers, files, and databases. The system must first authenticate an entity
        seeking access. Typically, the authentication function determines whether the user is
        permitted to access the system at all. Then the access control function determines if
        the specific requested access by this user is permitted. A security administrator main-
        tains an authorization database that specifies what type of access to which resources
        is allowed for this user. The access control function consults this database to deter-
        mine whether to grant access. An auditing function monitors and keeps a record of
        user accesses to system resources.
```

## Page 4

```text
                                                            4.1 / ACCESS CONTROL PRINCIPLES                       129
Table 4.1 Access Control Security Requirements (SP 800-171)
                                           Basic Security Requirements
  1 Limit information system access to authorized users, processes acting on behalf of authorized users, or
    devices (including other information systems).
  2 Limit information system access to the types of transactions and functions that authorized users are
    permitted to execute.
                                         Derived Security Requirements
  3 Control the flow of CUI in accordance with approved authorizations.
  4 Separate the duties of individuals to reduce the risk of malevolent activity without collusion.
  5 Employ the principle of least privilege, including for specific security functions and privileged accounts.
  6 Use non-privileged accounts or roles when accessing nonsecurity functions.
  7 Prevent non-privileged users from executing privileged functions and audit the execution of such functions.
  8 Limit unsuccessful logon attempts.
  9 Provide privacy and security notices consistent with applicable CUI rules.
 10 Use session lock with pattern-hiding displays to prevent access and viewing of data after period of inactivity.
 11 Terminate (automatically) a user session after a defined condition.
 12 Monitor and control remote access sessions.
 13 Employ cryptographic mechanisms to protect the confidentiality of remote access sessions.
 14 Route remote access via managed access control points.
 15 Authorize remote execution of privileged commands and remote access to security-relevant information.
 16 Authorize wireless access prior to allowing such connections.
 17 Protect wireless access using authentication and encryption.
 18 Control connection of mobile devices.
 19 Encrypt CUI on mobile devices.
 20 Verify and control/limit connections to and use of external information systems.
 21 Limit use of organizational portable storage devices on external information systems.
 22 Control CUI posted or processed on publicly accessible information systems.
 CUI = controlled unclassified information
 Source: From NIST SP 800-171 Protecting Controlled Unclassified Information in Nonfederal Information
 Systems and Organizations, December 2016 National Institute of Standards and Technology (NIST), United
 States Department of Commerce.


         service. This chapter deals with a narrower, more specific concept of access control:
         Access control implements a security policy that specifies who or what (e.g., in the
         case of a process) may have access to each specific system resource, and the type of
         access that is permitted in each instance.

         Access Control Context
         Figure 4.1 shows a broader context of access control. In addition to access control,
         this context involves the following entities and functions:
             • Authentication: Verification that the credentials of a user or other system entity
               are valid.
```

## Page 5

```text
                                 4.2 / SUBJECTS, OBJECTS, AND ACCESS RIGHTS            131
         In the simple model of Figure 4.1, the access control function is shown as a single
   logical module. In practice, a number of components may cooperatively share the access
   control function. All operating systems have at least a rudimentary, and in many cases
   a quite robust, access control component. Add-on security packages can supplement
   the native access control capabilities of the operating system. Particular applications
   or utilities, such as a database management system, also incorporate access control
   functions. External devices, such as firewalls, can also provide access control services.

   Access Control Policies
   An access control policy, which can be embodied in an authorization database, dic-
   tates what types of access are permitted, under what circumstances, and by whom.
   Access control policies are generally grouped into the following categories:
      • Discretionary access control (DAC): Controls access based on the identity of
        the requestor and on access rules (authorizations) stating what requestors are
        (or are not) allowed to do. This policy is termed discretionary because an entity
        might have access rights that permit the entity, by its own volition, to enable
        another entity to access some resource.
      • Mandatory access control (MAC): Controls access based on comparing secu-
        rity labels (which indicate how sensitive or critical system resources are) with
        security clearances (which indicate system entities are eligible to access certain
        resources). This policy is termed mandatory because an entity that has clearance
        to access a resource may not, just by its own volition, enable another entity to
        access that resource.
      • Role-based access control (RBAC): Controls access based on the roles that
        users have within the system and on rules stating what accesses are allowed to
        users in given roles.
      • Attribute-based access control (ABAC): Controls access based on attributes
        of the user, the resource to be accessed, and current environmental conditions.
         DAC is the traditional method of implementing access control, and is exam-
   ined in Sections 4.3 and 4.4. MAC is a concept that evolved out of requirements for
   military information security and is best covered in the context of trusted systems,
   which we deal with in Chapter 27. Both RBAC and ABAC have become increasingly
   popular, and are examined in Sections 4.5 and 4.6, respectively.
         These four policies are not mutually exclusive. An access control mechanism
   can employ two or even all three of these policies to cover different classes of system
   resources.


4.2 SUBJECTS, OBJECTS, AND ACCESS RIGHTS

   The basic elements of access control are: subject, object, and access right.
         A subject is an entity capable of accessing objects. Generally, the concept of
   subject equates with that of process. Any user or application actually gains access to
   an object by means of a process that represents that user or application. The process
   takes on the attributes of the user, such as access rights.
```

## Page 6

```text
132   CHAPTER 4 / ACCESS CONTROL

             A subject is typically held accountable for the actions they have initiated, and
       an audit trail may be used to record the association of a subject with security-relevant
       actions performed on an object by the subject.
             Basic access control systems typically define three classes of subject, with
       different access rights for each class:

          • Owner: This may be the creator of a resource, such as a file. For system resources,
            ownership may belong to a system administrator. For project resources, a proj-
            ect administrator or leader may be assigned ownership.
          • Group: In addition to the privileges assigned to an owner, a named group of
            users may also be granted access rights, such that membership in the group is
            sufficient to exercise these access rights. In most schemes, a user may belong
            to multiple groups.
          • World: The least amount of access is granted to users who are able to access the
            system but are not included in the categories owner and group for this resource.
             An object is a resource to which access is controlled. In general, an object is an
       entity used to contain and/or receive information. Examples include records, blocks,
       pages, segments, files, portions of files, directories, directory trees, mailboxes, mes-
       sages, and programs. Some access control systems also encompass, bits, bytes, words,
       processors, communication ports, clocks, and network nodes.
             The number and types of objects to be protected by an access control system
       depends on the environment in which access control operates and the desired trad-
       eoff between security on the one hand, and complexity, processing burden, and ease
       of use on the other hand.
             An access right describes the way in which a subject may access an object.
       Access rights could include the following:

          • Read: User may view information in a system resource (e.g., a file, selected
            records in a file, selected fields within a record, or some combination). Read
            access includes the ability to copy or print.
          • Write: User may add, modify, or delete data in system resource (e.g., files,
            records, programs). Write access includes read access.
          • Execute: User may execute specified programs.
          • Delete: User may delete certain system resources, such as files or records.
          • Create: User may create new files, records, or fields.
          • Search: User may list the files in a directory or otherwise search the directory.


 4.3 DISCRETIONARY ACCESS CONTROL

       As was previously stated, a discretionary access control scheme is one in which an
       entity may be granted access rights that permit the entity, by its own volition, to
       enable another entity to access some resource. A general approach to DAC, as exer-
       cised by an operating system or a database management system, is that of an access
       matrix. The access matrix concept was formulated by Lampson [LAMP69, LAMP71],
```

## Page 7

```text
                                     4.3 / DISCRETIONARY ACCESS CONTROL                 133
and subsequently refined by Graham and Denning [GRAH72, DENN71] and by
Harrison et al. [HARR76].
       One dimension of the matrix consists of identified subjects that may attempt
data access to the resources. Typically, this list will consist of individual users or user
groups, although access could be controlled for terminals, network equipment, hosts,
or applications instead of or in addition to users. The other dimension lists the objects
that may be accessed. At the greatest level of detail, objects may be individual data
fields. More aggregate groupings, such as records, files, or even the entire database,
may also be objects in the matrix. Each entry in the matrix indicates the access rights
of a particular subject for a particular object.
       Figure 4.2a, based on a figure in [SAND94], is a simple example of an access
matrix. Thus, user A owns files 1 and 3 and has read and write access rights to those
files. User B has read access rights to file 1, and so on.
       In practice, an access matrix is usually sparse and is implemented by decom-
position in one of two ways. The matrix may be decomposed by columns, yielding
access control lists (ACLs) (see Figure 4.2b). For each object, an ACL lists users and
their permitted access rights. The ACL may contain a default, or public, entry. This
allows users that are not explicitly listed as having special rights to have a default set
of rights. The default set of rights should always follow the rule of least privilege or
read-only access, whichever is applicable. Elements of the list may include individual
users as well as groups of users.
       When it is desired to determine which subjects have which access rights to a
particular resource, ACLs are convenient, because each ACL provides the informa-
tion for a given resource. However, this data structure is not convenient for determin-
ing the access rights available to a specific user.
       Decomposition by rows yields capability tickets (see Figure 4.2c). A capability
ticket specifies authorized objects and operations for a particular user. Each user has a
number of tickets and may be authorized to loan or give them to others. Because tickets
may be dispersed around the system, they present a greater security problem than access
control lists. The integrity of the ticket must be protected, and guaranteed (usually by
the operating system). In particular, the ticket must be unforgeable. One way to accom-
plish this is to have the operating system hold all tickets on behalf of users. These tickets
would have to be held in a region of memory inaccessible to users. Another alternative is
to include an unforgeable token in the capability. This could be a large random password,
or a cryptographic message authentication code. This value is verified by the relevant
resource whenever access is requested. This form of capability ticket is appropriate for
use in a distributed environment, when the security of its contents cannot be guaranteed.
       The convenient and inconvenient aspects of capability tickets are the opposite
of those for ACLs. It is easy to determine the set of access rights that a given user
has, but more difficult to determine the list of users with specific access rights for a
specific resource.
       [SAND94] proposes a data structure that is not sparse, like the access matrix,
but is more convenient than either ACLs or capability lists (see Table 4.2). An autho-
rization table contains one row for one access right of one subject to one resource.
Sorting or accessing the table by subject is equivalent to a capability list. Sorting or
accessing the table by object is equivalent to an ACL. A relational database can easily
implement an authorization table of this type.
```

## Page 8

```text
134      CHAPTER 4 / ACCESS CONTROL

                                                            OBJECTS
                                       File 1          File 2     File 3              File 4

                                       Own                          Own
                        User A         Read                         Read
                                       Write                        Write

                                                       Own
       SUBJECTS         User B         Read            Read         Write             Read
                                                       Write

                                                                                      Own
                                       Read
                        User C                         Read                           Read
                                       Write
                                                                                      Write

                                                          (a) Access matrix



File 1            A               B               C            User A           File 1         File 3
                 Own                                                            Own            Own
                                                 R
                  R               R                                               R              R
                                                 W
                  W                                                              W              W


File 2            B               C                            User B           File 1         File 2          File 3      File 4
                 Own                                                                           Own
                  R               R                                               R              R              W            R
                  W                                                                             W


File 3            A               B                            User C           File 1         File 2          File 4
                 Own                                                                                           Own
                                                                                 R
                  R               W                                                              R               R
                                                                                 W
                  W                                                                                             W


File 4             B              C                                           (c) Capability lists for files of part (a)
                                 Own
                   R              R
                                  W


      (b) Access control lists for files of part (a)

Figure 4.2        Example of Access Control Structures


            An Access Control Model
            This section introduces a general model for DAC developed by Lampson, Graham,
            and Denning [LAMP71, GRAH72, DENN71]. The model assumes a set of subjects,
            a set of objects, and a set of rules that govern the access of subjects to objects. Let us
            define the protection state of a system to be the set of information, at a given point in
            time, that specifies the access rights for each subject with respect to each object. We
            can identify three requirements: representing the protection state, enforcing access
            rights, and allowing subjects to alter the protection state in certain ways. The model
            addresses all three requirements, giving a general, logical description of a DAC system.
```

## Page 9

```text
                                    4.3 / DISCRETIONARY ACCESS CONTROL               135
           Table 4.2 Authorization Table for Files in Figure 4.2
              Subject         Access Mode              Object
                 A                Own                   File 1
                 A                Read                  File 1
                 A                Write                 File 1
                 A                Own                   File 3
                 A                Read                  File 3
                 A                Write                 File 3
                 B                Read                  File 1
                 B                Own                   File 2
                 B                Read                  File 2
                 B                Write                 File 2
                 B                Write                 File 3
                 B                Read                  File 4
                 C                Read                  File 1
                 C                Write                 File 1
                 C                Read                  File 2
                 C                Own                   File 4
                 C                Read                  File 4
                 C                Write                 File 4




     To represent the protection state, we extend the universe of objects in the access
control matrix to include the following:
   • Processes: Access rights include the ability to delete a process, stop (block), and
     wake up a process.
   • Devices: Access rights include the ability to read/write the device, to control its
     operation (e.g., a disk seek), and to block/unblock the device for use.
   • Memory locations or regions: Access rights include the ability to read/write
     certain regions of memory that are protected such that the default is to disal-
     low access.
   • Subjects: Access rights with respect to a subject have to do with the ability
     to grant or delete access rights of that subject to other objects, as explained
     subsequently.
      Figure 4.3 is an example. For an access control matrix A, each entry A[S, X]
contains strings, called access attributes, that specify the access rights of subject S to
object X. For example, in Figure 4.3, S1 may read file F1, because ‘read’ appears in
A[S1, F1].
      From a logical or functional point of view, a separate access control module
is associated with each type of object (see Figure 4.4). The module evaluates each
```

## Page 10

```text
136         CHAPTER 4 / ACCESS CONTROL

                                                              OBJECTS

                           Subjects                         Files              Processes       Disk drives
                   S1           S2          S3       F1              F2      P1        P2      D1       D2
                                          owner                      read
           S1    control       owner
                                          control
                                                    read*
                                                                    owner
                                                                            wakeup   wakeup   seek    owner
SUBJECTS




           S2               control                 write*      execute                       owner    seek*


           S3                             control                   write    stop



                           *     copy flag set

Figure 4.3 Extended Access Control Matrix


                request by a subject to access an object to determine if the access right exists. An
                access attempt triggers the following steps:
                  1. A subject S0 issues a request of type a for object X.
                  2. The request causes the system (the operating system or an access control interface
                     module of some sort) to generate a message of the form (S0, a, X) to the control-
                     ler for X.
                  3. The controller interrogates the access matrix A to determine if a is in A[S0, X].
                     If so, the access is allowed; if not, the access is denied and a protection violation
                     occurs. The violation should trigger a warning and appropriate action.
                      Figure 4.4 suggests that every access by a subject to an object is mediated by
                the controller for that object, and that the controller’s decision is based on the cur-
                rent contents of the matrix. In addition, certain subjects have the authority to make
                specific changes to the access matrix. A request to modify the access matrix is treated
                as an access to the matrix, with the individual entries in the matrix treated as objects.
                Such accesses are mediated by an access matrix controller, which controls updates
                to the matrix.
                      The model also includes a set of rules that govern modifications to the access
                matrix, as shown in Table 4.3. For this purpose, we introduce the access rights ‘owner’
                and ‘control’ and the concept of a copy flag, as explained in the subsequent paragraphs.
                      The first three rules deal with transferring, granting, and deleting access rights.
                Suppose the entry a* exists in A[S0, X]. This means S0 has access right a to subject
                X and, because of the presence of the copy flag, can transfer this right, with or with-
                out copy flag, to another subject. Rule R1 expresses this capability. A subject would
                transfer the access right without the copy flag if there were a concern that the new
                subject would maliciously transfer the right to another subject that should not have
                that access right. For example, S1 may place ‘read’ or ‘read*’ in any matrix entry in
                the F1 column. Rule R2 states that if S0 is designated as the owner of object X, then
                S0 can grant an access right to that object for any other subject. Rule R2 states that
```

## Page 11

```text
                                                    4.3 / DISCRETIONARY ACCESS CONTROL          137

                                           System intervention

         Subjects                Access control mechanisms                      Objects

            read F               (Si , read, F )               File
Si                                                                                  Files
                                                             system



                                                            Memory
                                                                                  Segments
                                                           addressing
                                                                                   & pages
                                                           hardware


           wakeup P            (Sj , wakeup, P)
Sj                                                          Process
                                                                                  Processes
                                                            manager



                                                           Terminal
                                                                                  Terminal
                                                           & device
                                                                                  & devices
                                                           manager


                                                           Instruction
                                                            decoding             Instructions
                                                            hardware
      grant a to Sn , X     (Sk , grant, a , Sn , X)
Sk
     delete b from Sp , Y   (Sm , delete, b, Sp , Y)        Access
Sm                                                          matrix
                                                            monitor



                                                             Access
                                                   write     matrix      read

Figure 4.4 An Organization of the Access Control Function


     S0 can add any access right to A[S, X] for any S, if S0 has ‘owner’ access to X. Rule R3
     permits S0 to delete any access right from any matrix entry in a row for which S0 con-
     trols the subject, and for any matrix entry in a column for which S0 owns the object.
     Rule R4 permits a subject to read that portion of the matrix that it owns or controls.
            The remaining rules in Table 4.3 govern the creation and deletion of subjects
     and objects. Rule R5 states that any subject can create a new object, which it owns,
     and can then grant and delete access to the object. Under Rule R6, the owner of an
     object can destroy the object, resulting in the deletion of the corresponding column
     of the access matrix. Rule R7 enables any subject to create a new subject; the creator
     owns the new subject and the new subject has control access to itself. Rule R8 permits
     the owner of a subject to delete the row and column (if there are subject columns)
     of the access matrix designated by that subject.
            The set of rules in Table 4.3 is an example of the rule set that could be defined
     for an access control system. The following are examples of additional or alternative
```

## Page 12

```text
138   CHAPTER 4 / ACCESS CONTROL

Table 4.3 Access Control System Commands
 Rule        Command (by S0)                 Authorization                     Operation
 R1                   a*             ‘=a*> in A[S0, X]                       a*
         transfer b      r to S, X                                 store b      r in A[S, X]
                      a                                                      a

 R2                a*                ‘owner’ in A[S0, X]å                    a*
         grant b      r to S, X                                    store b      r in A[S, X]
                   a                                                         a

 R3                                  ‘control’ in A[S0, S]
         delete A from S, X                   or                   delete a from A[S, X]

                                     ‘owner’ in A[S0, X]
 R4                                  ‘control’ in A[S0, S]
         w d read S, X                        or                   copy A[S, X] into w

                                     ‘owner’ in A[S0, X]
 R5      create object X             None                          add column for X to A; store
                                                                   ‘owner’ in A[S0, X]
 R6      destroy object X            ‘owner’ in A[S0, X]           delete column for X from A
 R7      create subject S            none                          add row for S to A; execute
                                                                   create object S; store
                                                                   ‘control’ in A[S, S]
 R8      destroy subject S           ‘owner’ in A[S0, S]           delete row for S from A;
                                                                   execute destroy object S




        rules that could be included. A transfer-only right could be defined, which results in
        the transferred right being added to the target subject and deleted from the transfer-
        ring subject. The number of owners of an object or a subject could be limited to one
        by not allowing the copy flag to accompany the owner right.
               The ability of one subject to create another subject and to have ‘owner’ access
        right to that subject can be used to define a hierarchy of subjects. For example, in
        Figure 4.3, S1 owns S2 and S3, so S2 and S3 are subordinate to S1. By the rules of Table
        4.3, S1 can grant and delete to S2 access rights that S1 already has. Thus, a subject can
        create another subject with a subset of its own access rights. This might be useful, for
        example, if a subject is invoking an application that is not fully trusted and does not
        want that application to be able to transfer access rights to other subjects.

        Protection Domains
        The access control matrix model that we have discussed so far associates a set
        of capabilities with a user. A more general and more flexible approach, proposed
        in [LAMP71], is to associate capabilities with protection domains. A protection
        domain is a set of objects together with access rights to those objects. In terms
        of the access matrix, a row defines a protection domain. So far, we have equated
        each row with a specific user. So, in this limited model, each user has a protection
        domain, and any processes spawned by the user have access rights defined by the
        same protection domain.
```

## Page 13

```text
                                    4.4 / EXAMPLE: UNIX FILE ACCESS CONTROL                139
         A more general concept of protection domain provides more flexibility. For
   example, a user can spawn processes with a subset of the access rights of the user,
   defined as a new protection domain. This limits the capability of the process. Such a
   scheme could be used by a server process to spawn processes for different classes of
   users. Also, a user could define a protection domain for a program that is not fully
   trusted, so its access is limited to a safe subset of the user’s access rights.
         The association between a process and a domain can be static or dynamic. For
   example, a process may execute a sequence of procedures and require different access
   rights for each procedure, such as read file and write file. In general, we would like
   to minimize the access rights that any user or process has at any one time; the use of
   protection domains provides a simple means to satisfy this requirement.
         One form of protection domain has to do with the distinction made in many
   operating systems, such as UNIX, between user and kernel mode. A user program
   executes in a user mode, in which certain areas of memory are protected from the
   user’s use and in which certain instructions may not be executed. When the user pro-
   cess calls a system routine, that routine executes in a system mode, or what has come
   to be called kernel mode, in which privileged instructions may be executed and in
   which protected areas of memory may be accessed.


4.4 EXAMPLE: UNIX FILE ACCESS CONTROL

   For our discussion of UNIX file access control, we first introduce several basic con-
   cepts concerning UNIX files and directories.
          All types of UNIX files are administered by the operating system by means of
   inodes. An inode (index node) is a control structure that contains the key informa-
   tion needed by the operating system for a particular file. Several file names may be
   associated with a single inode, but an active inode is associated with exactly one file,
   and each file is controlled by exactly one inode. The attributes of the file as well as
   its permissions and other control information are stored in the inode. On the disk,
   there is an inode table, or inode list, that contains the inodes of all the files in the file
   system. When a file is opened, its inode is brought into main memory and stored in
   a memory-resident inode table.
          Directories are structured in a hierarchical tree. Each directory can contain
   files and/or other directories. A directory that is inside another directory is referred
   to as a subdirectory. A directory is simply a file that contains a list of file names plus
   pointers to associated inodes. Thus, associated with each directory is its own inode.

   Traditional UNIX File Access Control
   Most UNIX systems depend on, or at least are based on, the file access control scheme
   introduced with the early versions of UNIX. Each UNIX user is assigned a unique
   user identification number (user ID). A user is also a member of a primary group,
   and possibly a number of other groups, each identified by a group ID. When a file is
   created, it is designated as owned by a particular user and marked with that user’s
   ID. It also belongs to a specific group, which initially is either its creator’s primary
   group, or the group of its parent directory if that directory has SetGID permission
```

## Page 14

```text
140   CHAPTER 4 / ACCESS CONTROL

       set. Associated with each file is a set of 12 protection bits. The owner ID, group ID,
       and protection bits are part of the file’s inode.
             Nine of the protection bits specify read, write, and execute permission for the
       owner of the file, other members of the group to which this file belongs, and all other
       users. These form a hierarchy of owner, group, and all others, with the highest relevant
       set of permissions being used. Figure 4.5a shows an example in which the file owner
       has read and write access; all other members of the file’s group have read access; and
       users outside the group have no access rights to the file. When applied to a directory,
       the read and write bits grant the right to list and to create/rename/delete files in the
       directory.1 The execute bit grants the right to descend into the directory or search it
       for a filename.




                                                                          ss



                                                                                       s



                                                                                                    s
                                                                                     as
                                                                        la




                                                                                                  as
                                                                                    cl
                                                                       rc




                                                                                                cl
                                                                                 up
                                                                    ne




                                                                                              er
                                                                               ro



                                                                                            th
                                                                   w
                                                                 O



                                                                              G



                                                                                          O
                                                                rw-          r--          ---
                           user: :rw-
                           group::r--
                           other::---

                            (a) Traditional UNIX approach (minimal access control list)
                                                                          ss



                                                                                       s



                                                                                                   s
                                                                                     as
                                                                        la




                                                                                                  as
                                                                                    cl
                                                                       rc




                                                                                                cl
                                                                                 up
                                                                    ne




                                                                                              er
                                                                               ro



                                                                                            th
                                                                   w
                                                                 O



                                                                              G



                                                                                          O




                                                                rw-          rw-          ---

                        user: :rw-

           Masked       user:joe:rw-
            entries     group::r--
                        mask::rw-
                        other::---
                                            (b) Extended access control list
           Figure 4.5   UNIX File Access Control

       1
        Note that the permissions that apply to a directory are distinct from those that apply to any file or direc-
       tory it contains. The fact that a user has the right to write to the directory does not give the user the right
       to write to a file in that directory. That is governed by the permissions of the specific file. The user would,
       however, have the right to rename the file.
```

## Page 15

```text
                                   4.4 / EXAMPLE: UNIX FILE ACCESS CONTROL                   141
      The remaining three bits define special additional behavior for files or direc-
tories. Two of these are the “set user ID” (SetUID) and “set group ID” (SetGID)
permissions. If these are set on an executable file, the operating system functions as
follows. When a user (with execute privileges for this file) executes the file, the sys-
tem temporarily allocates the rights of the user’s ID of the file creator, or the file’s
group, respectively, to those of the user executing the file. These are known as the
“effective user ID” and “effective group ID” and are used in addition to the “real user
ID” and “real group ID” of the executing user when making access control decisions
for this program. This change is only effective while the program is being executed.
This feature enables the creation and use of privileged programs that may use files
normally inaccessible to other users. It enables users to access certain files in a con-
trolled fashion. Alternatively, when applied to a directory, the SetGID permission
indicates that newly created files will inherit the group of this directory. The SetUID
permission is ignored.
      The final permission bit is the “sticky” bit. When set on a file, this originally indi-
cated that the system should retain the file contents in memory following execution.
This is no longer used. When applied to a directory, though, it specifies that only the
owner of any file in the directory can rename, move, or delete that file. This is useful
for managing files in shared temporary directories.
      One particular user ID is designated as “superuser.” The superuser is exempt
from the usual file access control constraints and has systemwide access. Any pro-
gram that is owned by, and SetUID to, the “superuser” potentially grants unrestricted
access to the system to any user executing that program. Hence great care is needed
when writing such programs.
      This access scheme is adequate when file access requirements align with users
and a modest number of groups of users. For example, suppose a user wants to give
read access for file X to users A and B, and read access for file Y to users B and C.
We would need at least two user groups, and user B would need to belong to both
groups in order to access the two files. However, if there are a large number of differ-
ent groupings of users requiring a range of access rights to different files, then a very
large number of groups may be needed to provide this. This rapidly becomes unwieldy
and difficult to manage, if even possible at all.2 One way to overcome this problem is
to use access control lists, which are provided in most modern UNIX systems.
      A final point to note is that the traditional UNIX file access control scheme
implements a simple protection domain structure. A domain is associated with the
user, and switching the domain corresponds to changing the user ID temporarily.

Access Control Lists in UNIX
Many modern UNIX and UNIX-based operating systems support access control
lists, including FreeBSD, OpenBSD, Linux, and Solaris. In this section, we describe
FreeBSD, but other implementations have essentially the same features and interface.
The feature is referred to as extended access control list, while the traditional UNIX
approach is referred to as minimal access control list.


2
 Most UNIX systems impose a limit on the maximum number of groups to which any user may belong, as
well as to the total number of groups possible on the system.
```

## Page 16

```text
142   CHAPTER 4 / ACCESS CONTROL

             FreeBSD allows the administrator to assign a list of UNIX user IDs and
       groups to a file by using the setfacl command. Any number of users and groups
       can be associated with a file, each with three protection bits (read, write, execute),
       offering a flexible mechanism for assigning access rights. A file need not have an
       ACL but may be protected solely by the traditional UNIX file access mechanism.
       FreeBSD files include an additional protection bit that indicates whether the file
       has an extended ACL.
             FreeBSD and most UNIX implementations that support extended ACLs use
       the following strategy (e.g., Figure 4.5b):
         1. The owner class and other class entries in the 9-bit permission field have the
            same meaning as in the minimal ACL case.
         2. The group class entry specifies the permissions for the owner group for this file.
            These permissions represent the maximum permissions that can be assigned to
            named users or named groups, other than the owning user. In this latter role, the
            group class entry functions as a mask.
         3. Additional named users and named groups may be associated with the file, each
            with a 3-bit permission field. The permissions listed for a named user or named
            group are compared to the mask field. Any permission for the named user or
            named group that is not present in the mask field is disallowed.
            When a process requests access to a file system object, two steps are performed.
       Step 1 selects the ACL entry that most closely matches the requesting process. The
       ACL entries are looked at in the following order: owner, named users, (owning or
       named) groups, others. Only a single entry determines access. Step 2 checks if the
       matching entry contains sufficient permissions. A process can be a member in more
       than one group; so more than one group entry can match. If any of these matching
       group entries contain the requested permissions, one that contains the requested per-
       missions is picked (the result is the same no matter which entry is picked). If none of
       the matching group entries contains the requested permissions, access will be denied
       no matter which entry is picked.


 4.5 ROLE-BASED ACCESS CONTROL

       Traditional DAC systems define the access rights of individual users and groups of
       users. In contrast, RBAC is based on the roles that users assume in a system rather
       than the user’s identity. Typically, RBAC models define a role as a job function within
       an organization. RBAC systems assign access rights to roles instead of individual
       users. In turn, users are assigned to different roles, either statically or dynamically,
       according to their responsibilities.
             RBAC now enjoys widespread commercial use and remains an area of active
       research. The National Institute of Standards and Technology (NIST) has issued a stan-
       dard, FIPS PUB 140-3 (Security Requirements for Cryptographic Modules, September
       2009), that requires support for access control and administration through roles.
             The relationship of users to roles is many to many, as is the relationship of roles
       to resources, or system objects (see Figure 4.6). The set of users changes, in some
```

## Page 17

```text
                                            4.5 / ROLE-BASED ACCESS CONTROL          143
        Users                            Roles                          Resources




                                         Role 1




                                         Role 2




                                         Role 3




Figure 4.6 Users, Roles, and Resources


 environments frequently, and the assignment of a user to one or more roles may also
 be dynamic. The set of roles in the system in most environments is relatively static,
 with only occasional additions or deletions. Each role will have specific access rights
 to one or more resources. The set of resources and the specific access rights associated
 with a particular role are also likely to change infrequently.
       We can use the access matrix representation to depict the key elements of an
 RBAC system in simple terms, as shown in Figure 4.7. The upper matrix relates
 individual users to roles. Typically there are many more users than roles. Each matrix
 entry is either blank or marked, the latter indicating that this user is assigned to this
 role. Note a single user may be assigned multiple roles (more than one mark in a
 row) and multiple users may be assigned to a single role (more than one mark in a
```

## Page 18

```text
144      CHAPTER 4 / ACCESS CONTROL

                                  R1        R2                   Rn

                           U1


                           U2


                           U3


                           U4


                           U5


                           U6




                           Um




                                                      OBJECTS
               R1        R2        Rn         F1         F2       P1       P2       D1        D2

                                  owner                 read
        R1    control   owner
                                  control
                                            read *
                                                       owner
                                                                 wakeup   wakeup    seek     owner


        R2              control             write *    execute                     owner     seek *
ROLES




        Rn                        control               write     stop


Figure 4.7 Access Control Matrix Representation of RBAC


             column). The lower matrix has the same structure as the DAC access control matrix,
             with roles as subjects. Typically, there are few roles and many objects, or resources. In
             this matrix, the entries are the specific access rights enjoyed by the roles. Note a role
             can be treated as an object, allowing the definition of role hierarchies.
                   RBAC lends itself to an effective implementation of the principle of least privi-
             lege, referred to in Chapter 1. Each role should contain the minimum set of access
```

## Page 19

```text
                                               4.5 / ROLE-BASED ACCESS CONTROL       145
rights needed for that role. A user is assigned to a role that enables him or her to
perform only what is required for that role. Multiple users assigned to the same role
enjoy the same minimal set of access rights.

RBAC Reference Models
A variety of functions and services can be included under the general RBAC
approach. To clarify the various aspects of RBAC, it is useful to define a set of abstract
models of RBAC functionality.
      [SAND96] defines a family of reference models that has served as the basis for
ongoing standardization efforts. This family consists of four models that are related
to each other, as shown in Figure 4.8a and Table 4.4. RBAC 0 contains the minimum
functionality for an RBAC system. RBAC 1 includes the RBAC 0 functionality and
adds role hierarchies, which enable one role to inherit permissions from another role.
RBAC 2 includes RBAC 0 and adds constraints, which restrict the ways in which the


                                          RBAC3
                                     Consolidated model


                            RBAC1                     RBAC2
                        Role hierarchies             Constraints


                                           RBAC0
                                          Base model

                             (a) Relationship among RBAC models



                                      Role
                                 hierarchy (RH)                       Oper-
                                                                      ations

                         User                      Permission
                   assignment (UA)              assignment (PA)
         Users                         Roles
                                                                   Permissions

   user_sessions                     session_roles

                                                                     Objects


                      Sessions



                                       (b) RBAC models

   Figure 4.8 A Family of Role-Based Access Control Models RBAC 0 is the
   minimum requirement for an RBAC system. RBAC 1 adds role hierarchies
   and RBAC 2 adds constraints. RBAC 3 includes RBAC 1 and RBAC 2.
```

## Page 20

```text
146   CHAPTER 4 / ACCESS CONTROL

               Table 4.4   Scope RBAC Models
                 Models              Hierarchies            Constraints
                 RBAC 0                  No                     No
                 RBAC 1                  Yes                    No
                 RBAC 2                  No                     Yes
                 RBAC 3                  Yes                    Yes



       components of an RBAC system may be configured. RBAC 3 contains the functional-
       ity of RBAC 0, RBAC 1, and RBAC 2.
       BASE MODEL—RBAC0 Figure 4.8b, without the role hierarchy and constraints,
       contains the four types of entities in an RBAC 0 system:
          • User: An individual that has access to this computer system. Each individual
            has an associated user ID.
          • Role: A named job function within the organization that controls this computer
            system. Typically, associated with each role is a description of the authority and
            responsibility conferred on this role, and on any user who assumes this role.
          • Permission: An approval of a particular mode of access to one or more objects.
            Equivalent terms are access right, privilege, and authorization.
          • Session: A mapping between a user and an activated subset of the set of roles
            to which the user is assigned.
              The arrowed lines in Figure 4.8b indicate relationships, or mappings, with a
       single arrowhead indicating one, and a double arrowhead indicating many. Thus, there
       is a many-to-many relationship between users and roles: One user may have multiple
       roles, and multiple users may be assigned to a single role. Similarly, there is a many-
       to-many relationship between roles and permissions. A session is used to define a
       temporary one-to-many relationship between a user and one or more of the roles to
       which the user has been assigned. The user establishes a session with only the roles
       needed for a particular task; this is an example of the concept of least privilege.
              The many-to-many relationships between users and roles and between roles
       and permissions provide a flexibility and granularity of assignment not found in con-
       ventional DAC schemes. Without this flexibility and granularity, there is a greater risk
       that a user may be granted more access to resources than is needed because of the
       limited control over the types of access that can be allowed. The NIST RBAC docu-
       ment gives the following examples: Users may need to list directories and modify
       existing files without creating new files, or they may need to append records to a file
       without modifying existing records.
       ROLE HIERARCHIES—RBAC1 Role hierarchies provide a means of reflecting the
       hierarchical structure of roles in an organization. Typically, job functions with greater
       responsibility have greater authority to access resources. A subordinate job function
       may have a subset of the access rights of the superior job function. Role hierarchies
       make use of the concept of inheritance to enable one role to implicitly include access
       rights associated with a subordinate role.
```

## Page 21

```text
                                                  4.5 / ROLE-BASED ACCESS CONTROL                  147
      Figure 4.9 is an example of a diagram of a role hierarchy. By convention, sub-
ordinate roles are lower in the diagram. A line between two roles implies the upper
role includes all of the access rights of the lower role, as well as other access rights not
available to the lower role. One role can inherit access rights from multiple subordi-
nate roles. For example, in Figure 4.9, the Project Lead role includes all of the access
rights of the Production Engineer role and of the Quality Engineer role. More than
one role can inherit from the same subordinate role. For example, both the Produc-
tion Engineer role and the Quality Engineer role include all of the access rights of
the Engineer role. Additional access rights are also assigned to the Production Engi-
neer Role, and a different set of additional access rights are assigned to the Quality
Engineer role. Thus, these two roles have overlapping access rights, namely, the access
rights they share with the Engineer role.
CONSTRAINTS—RBAC2 Constraints provide a means of adapting RBAC to the
specifics of administrative and security policies in an organization. A constraint is a
defined relationship among roles or a condition related to roles. [SAND96] lists the fol-
lowing types of constraints: mutually exclusive roles, cardinality, and prerequisite roles.
      Mutually exclusive roles are roles such that a user can be assigned to only one
role in the set. This limitation could be a static one, or it could be dynamic, in the
sense that a user could be assigned only one of the roles in the set for a session. The
mutually exclusive constraint supports a separation of duties and capabilities within
an organization. This separation can be reinforced or enhanced by use of mutually
exclusive permission assignments. With this additional constraint, a mutually exclu-
sive set of roles has the following properties:
  1. A user can only be assigned to one role in the set (either during a session or
     statically).
  2. Any permission (access right) can be granted to only one role in the set.


                                             Director




               Project Lead 1                                        Project Lead 2




  Production                     Quality                Production                     Quality
  Engineer 1                    Engineer 1              Engineer 2                    Engineer 2




                Engineer 1                                            Engineer 2




                                      Engineering dept.

  Figure 4.9   Example of Role Hierarchy
```

## Page 22

```text
148   CHAPTER 4 / ACCESS CONTROL

             Thus, the set of mutually exclusive roles have non overlapping permissions. If
       two users are assigned to different roles in the set, then the users have non overlapping
       permissions while assuming those roles. The purpose of mutually exclusive roles is to
       increase the difficulty of collusion among individuals of different skills or divergent
       job functions to thwart security policies.
             Cardinality refers to setting a maximum number with respect to roles. One such
       constraint is to set a maximum number of users that can be assigned to a given role.
       For example, a project leader role or a department head role might be limited to a
       single user. The system could also impose a constraint on the number of roles that
       a user is assigned to, or the number of roles a user can activate for a single session.
       Another form of constraint is to set a maximum number of roles that can be granted
       a particular permission; this might be a desirable risk mitigation technique for a sensi-
       tive or powerful permission.
             A system might be able to specify a prerequisite role, which dictates a user can
       only be assigned to a particular role if it is already assigned to some other specified
       role. A prerequisite can be used to structure the implementation of the least privilege
       concept. In a hierarchy, it might be required that a user can be assigned to a senior
       (higher) role only if it is already assigned an immediately junior (lower) role. For
       example, in Figure 4.9 a user assigned to a Project Lead role must also be assigned to
       the subordinate Production Engineer and Quality Engineer roles. Then, if the user
       does not need all of the permissions of the Project Lead role for a given task, the
       user can invoke a session using only the required subordinate role. Note the use of
       prerequisites tied to the concept of hierarchy requires the RBAC 3 model.


 4.6 ATTRIBUTE-BASED ACCESS CONTROL

       A relatively recent development in access control technology is the attribute-based
       access control (ABAC) model. An ABAC model can define authorizations that
       express conditions on properties of both the resource and the subject. For example,
       consider a configuration in which each resource has an attribute that identifies the
       subject that created the resource. Then, a single access rule can specify the owner-
       ship privilege for all the creators of every resource. The strength of the ABAC
       approach is its flexibility and expressive power. [PLAT13] points out that the main
       obstacle to its adoption in real systems has been concern about the performance
       impact of evaluating predicates on both resource and user properties for each access.
       However, for applications such as cooperating Web services and cloud comput-
       ing, this increased performance cost is less noticeable because there is already a
       relatively high performance cost for each access. Thus, Web services have been pio-
       neering technologies for implementing ABAC models, especially through the intro-
       duction of the eXtensible Access Control Markup Language (XAMCL) [BEUC13],
       and there is considerable interest in applying the ABAC model to cloud services
       [IQBA12, YANG12].
             There are three key elements to an ABAC model: attributes, which are defined
       for entities in a configuration; a policy model, which defines the ABAC policies; and
       the architecture model, which applies to policies that enforce access control. We will
       examine these elements in turn.
```

## Page 23

```text
                                  4.6 / ATTRIBUTE-BASED ACCESS CONTROL              149

Attributes
Attributes are characteristics that define specific aspects of the subject, object, envi-
ronment conditions, and/or requested operations that are predefined and preassigned
by an authority. Attributes contain information that indicates the class of informa-
tion given by the attribute, a name, and a value (e.g., Class = HospitalRecordsAccess,
Name = PatientInformationAccess, Value = MFBusinessHoursOnly).
      The following are the three types of attributes in the ABAC model:
   • Subject attributes: A subject is an active entity (e.g., a user, an application, a
     process, or a device) that causes information to flow among objects or changes
     the system state. Each subject has associated attributes that define the identity
     and characteristics of the subject. Such attributes may include the subject’s
     identifier, name, organization, job title, and so on. A subject’s role can also be
     viewed as an attribute.
   • Object attributes: An object, also referred to as a resource, is a passive (in the
     context of the given request) information system–related entity (e.g., devices,
     files, records, tables, processes, programs, networks, domains) containing or
     receiving information. As with subjects, objects have attributes that can be lever-
     aged to make access control decisions. A Microsoft Word document, for example,
     may have attributes such as title, subject, date, and author. Object attributes can
     often be extracted from the metadata of the object. In particular, a variety of
     Web service metadata attributes may be relevant for access control purposes,
     such as ownership, service taxonomy, or even Quality of Service (QoS) attributes.
   • Environment attributes: These attributes have so far been largely ignored in
     most access control policies. They describe the operational, technical, and even
     situational environment or context in which the information access occurs. For
     example, attributes, such as current date and time, the current virus/hacker
     activities, and the network’s security level (e.g., Internet vs. intranet), are not
     associated with a particular subject nor a resource, but may nonetheless be
     relevant in applying an access control policy.
      ABAC is a logical access control model that is distinguishable because it con-
trols access to objects by evaluating rules against the attributes of entities (subject
and object), operations, and the environment relevant to a request. ABAC relies
upon the evaluation of attributes of the subject, attributes of the object, and a for-
mal relationship or access control rule defining the allowable operations for subject-
object attribute combinations in a given environment. All ABAC solutions contain
these basic core capabilities to evaluate attributes and enforce rules or relationships
between those attributes. ABAC systems are capable of enforcing DAC, RBAC, and
MAC concepts. ABAC enables fine-grained access control, which allows for a higher
number of discrete inputs into an access control decision, providing a bigger set of
possible combinations of those variables to reflect a larger and more definitive set
of possible rules, policies, or restrictions on access. Thus, ABAC allows an unlimited
number of attributes to be combined to satisfy any access control rule. Moreover,
ABAC systems can be implemented to satisfy a wide array of requirements from
basic access control lists through advanced expressive policy models that fully lever-
age the flexibility of ABAC.
```

## Page 24

```text
150     CHAPTER 4 / ACCESS CONTROL

          ABAC Logical Architecture
          Figure 4.10 illustrates in a logical architecture the essential components of an ABAC
          system. An access by a subject to an object proceeds according to the following steps:
              1. A subject requests access to an object. This request is routed to an access control
                 mechanism.
              2. The access control mechanism is governed by a set of rules (2a) that are defined
                 by a preconfigured access control policy. Based on these rules, the access control
                 mechanism assesses the attributes of the subject (2b), object (2c), and current
                 environmental conditions (2d) to determine authorization.
              3. The access control mechanism grants the subject access to the object if access
                 is authorized, and denies access if it is not authorized.
                It is clear from the logical architecture that there are four independent sources
          of information used for the access control decision. The system designer can decide
          which attributes are important for access control with respect to subjects, objects, and


                           Subject                         Object                     Environmental
                          attributes                      attributes                    attributes




                               Clearance                            Owner                     Temperature
                       Name                             Type                          Time
                                                                 Classification                   Security
                        Etc.                             Etc.                          Etc.


                          2b                                2c                               2d




                                                                                              Permit

                                       1                                          3

                                               Access
                                              control                                         Deny
                                           mechanism
      Subject (user)
                                                                      2a




                                                        Access control
                                                           policies

  Figure 4.10 ABAC Scenario
```

## Page 25

```text
                                  4.6 / ATTRIBUTE-BASED ACCESS CONTROL              151
environmental conditions. The system designer or other authority can then define
access control policies, in the form of rules, for any desired combination of attri-
butes of subject, object, and environmental conditions. It should be evident that this
approach is very powerful and flexible. However, the cost, both in terms of the com-
plexity of the design and implementation, and in terms of the performance impact,
is likely to exceed that of other access control approaches. This is a trade-off that the
system authority must make.
       Figure 4.11, taken from NIST SP 800-162 [Guide to Attribute Based Access Con-
trol (ABAC) Definition and Considerations, January 2014], provides a useful way
of grasping the scope of an ABAC model compared to a DAC model using access
control lists (ACLs). This figure not only illustrates the relative complexity of the two
models, but also clarifies the trust requirements of the two models. A comparison
of representative trust relationships (indicated by arrowed lines) for ACL use and
ABAC use shows that there are many more complex trust relationships required for
ABAC to work properly. Ignoring the commonalities in both parts of Figure 4.11,
one can observe that with ACLs the root of trust is with the object owner, who ulti-
mately enforces the object access rules by provisioning access to the object through
addition of a user to an ACL. In ABAC, the root of trust is derived from many sources
of which the object owner has no control, such as Subject Attribute Authorities,
Policy Developers, and Credential Issuers. Accordingly, SP 800-162 recommended
that an enterprise governance body be formed to manage all identity, credential,
and access management capability deployment and operation and that each sub-
ordinate organization maintain a similar body to ensure consistency in managing
the deployment and paradigm shift associated with enterprise ABAC implementa-
tion. Additionally, it is recommended that an enterprise develop a trust model that
can be used to illustrate the trust relationships and help determine ownership and
liability of information and services, needs for additional policy and governance, and
requirements for technical solutions to validate or enforce trust relationships. The
trust model can be used to help influence organizations to share their information
with clear expectations of how that information will be used and protected and to
be able to trust the information and attribute and authorization assertions coming
from other organizations.

ABAC Policies
A policy is a set of rules and relationships that govern allowable behavior within an
organization, based on the privileges of subjects and how resources or objects are to
be protected under which environment conditions. In turn, privileges represent the
authorized behavior of a subject; they are defined by an authority and embodied
in a policy. Other terms that are commonly used instead of privileges are rights,
authorizations, and entitlements. Policy is typically written from the perspective of
the object that needs protecting, and the privileges available to subjects.
      We now define an ABAC policy model, based on the model presented in
[YUAN05]. The following conventions are used:
  1. S, O, and E are subjects, objects, and environments, respectively;
  2. SAk (1 … k … K), OAm (1 … m … M), and EAn (1 … n … N) are the pre-
     defined attributes for subjects, objects, and environments, respectively;
```

## Page 26

```text
152     CHAPTER 4 / ACCESS CONTROL

                       Proper
                 credential issuance
                                              Identity
                                             credential
 Credential validation

               Strength of
      credential protection

                                                             Access control                   Access control
  Subject                Authentication                                                                                        Object
                                                               decision                        enforcement

                                          Network                                      Object access rule enforcement
            Physical                      authentication
              access                                                                           Access provisioning
                                             Network
                                             credential                                       Group management
                                          Digital identity
                  Network access          provisioning                  Access control list



                                                    (a) ACL Trust Chain



                                              Identity                           Subject                 Object
                                             credential                         attributes              attributes
                      Proper
                credential issuance           Authoritative subject                                               Authoritative
                                                   attribute stores                                               object attributes
Credential validation                          Attribute provisioning                                           Common object
                                                   Common subject                                               attribute taxonomy
             Strength of
                                                 attribute taxonomy
    credential protection
                                                  Attribute integrity                                          Attribute integrity

                                                             Access control                   Access control
  Subject                Authentication                                                                                        Object
                                                               decision                        enforcement

                                          Network                                      Object access rule enforcement
            Physical                      authentication
              access                                                                           Access provisioning
                                             Network
                                             credential                                       Group management
                                          Digital identity
                  Network access          provisioning                        Rules



                                                   (b) ABAC Trust Chain

Figure 4.11 ACL and ABAC Trust Relationships


               3. ATTR(s), ATTR(o), and ATTR(e) are attribute assignment relations for subject
                  s, object o, and environment e, respectively:

                                               ATTR(s) ⊆ SA1 × SA2 × ... × SAK
                                               ATTR(r) ⊆ OA1 × OA2 × ... × OAM
                                               ATTR(o) ⊆ EA1 × EA2 × ... × EAN
```

## Page 27

```text
                                   4.6 / ATTRIBUTE-BASED ACCESS CONTROL                  153
     We also use the function notation for the value assignment of individual attributes.
     For example:

                          Role(s) = “Service Consumer”
                          ServiceOwner(o) = “XYZ, Inc.”
                          CurrentDate(e) = “01-23-2005”

  4. In the most general form, a Policy Rule, which decides on whether a subject s
     can access an object o in a particular environment e, is a Boolean function of the
     attributes of s, o, and e:

     Rule: can_access (s, o, e) d f(ATTR(s), ATTR(o), ATTR(e))

     Given all the attribute assignments of s, o, and e, if the function’s evaluation is true,
     then the access to the resource is granted; otherwise the access is denied.
  5. A policy rule base or policy store may consist of a number of policy rules, cov-
     ering many subjects and objects within a security domain. The access control
     decision process in essence amounts to the evaluation of applicable policy rules
     in the policy store.
      Now consider the example of an online entertainment store that streams movies
to users for a flat monthly fee. We will use this example to contrast RBAC and ABAC
approaches. The store must enforce the following access control policy based on the
user’s age and the movie’s content rating:

                Movie Rating              Users Allowed Access
                      R                      Age 17 and older
                    PG-13                    Age 13 and older
                      G                         Everyone


      In an RBAC model, every user would be assigned one of three roles: Adult,
Juvenile, or Child, possibly during registration. There would be three permis-
sions created: Can view R-rated movies, Can view PG-13-rated movies, and Can
view G-rated movies. The Adult role gets assigned with all three permissions; the
Juvenile role gets Can view PG-13-rated movies and Can view G-rated movies
permissions, and the Child role gets the Can view G-rated movies permission only.
Both the user-to-role and permission-to-role assignments are manual administra-
tive tasks.
      The ABAC approach to this application does not need to explicitly define roles.
Instead, whether a user u can access or view a movie m (in a security environment
e which is ignored here) would be resolved by evaluating a policy rule such as the
following:
 R1:can_access(u, m, e) d
    (Age(u) ≥ 17 ¿ Rating(m) ∈ {R, PG-13, G}) ¡
    (Age(u) ≥ 13 ¿ Age(u) < 17 ¿ Rating(m) ∈ {PG-13, G}) ¡
    (Age(u) < 13 ¿ Rating(m) ∈ {G})
```

## Page 28

```text
154   CHAPTER 4 / ACCESS CONTROL

       where Age and Rating are the subject attribute and the object attribute, respectively.
       The advantage of the ABAC model shown here is that it eliminates the definition and
       management of static roles, hence eliminating the need for the administrative tasks
       for user-to-role assignment and permission-to-role assignment.
             The advantage of ABAC is more clearly seen when we impose finer-grained
       policies. For example, suppose movies are classified as either New Release or Old
       Release, based on release date compared to the current date, and users are classi-
       fied as Premium User and Regular User, based on the fee they pay. We would like
       to enforce a policy that only premium users can view new movies. For the RBAC
       model, we would have to double the number of roles, to distinguish each user
       by age and fee, and we would have to double the number of separate permissions
       as well.
             In general, if there are K subject attributes and M object attributes, and if for
       each attribute, Range() denotes the range of possible values it can take, then the
       respective number of roles and permissions required for an RBAC model are:


                            q Range (SAk) and         q Range (SAm)
                             K                         M

                           k=1                        m=1


              Thus, we can see that as the number of attributes increases to accommodate
       finer-grained policies, the number of roles and permissions grows exponentially.
       In contrast, the ABAC model deals with additional attributes in an efficient way.
       For this example, the policy R1 defined previously still applies. We need two new
       rules:
         R2:can_access(u, m, e) d
            (MembershipType(u) = Premium) ¡
            (MembershipType(u) = Regular ¿ MovieType(m) = OldRelease)
         R3:can_access(u, m, e) d R1 ¿ R2
             With the ABAC model, it is also easy to add environmental attributes. Suppose
       we wish to add a new policy rule that is expressed in words as follows: Regular users
       are allowed to view new releases in promotional periods. This would be difficult to
       express in an RBAC model. In an ABAC model, we only need to add a conjunctive
       (AND) rule that checks to see the environmental attribute today’s date falls in a
       promotional period.



 4.7 IDENTITY, CREDENTIAL, AND ACCESS MANAGEMENT

       We now examine some concepts that are relevant to an access control approach
       centered on attributes. This section provides an overview of the concept of identity,
       credential, and access management (ICAM), and then Section 4.8 will discuss the use
       of a trust framework for exchanging attributes.
             ICAM is a comprehensive approach to managing and implementing digital
       identities (and associated attributes), credentials, and access control. ICAM has been
       developed by the U.S. government, but is applicable not only to government agencies,
```
