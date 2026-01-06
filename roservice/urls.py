from django.contrib import admin
from django.urls import path
from mainApp import views
from mainApp import backend,sitemap
from mainApp import api
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home_page),
    path('downloadService/', views.downloadService, name='downloadService'),
    path('uploadService/', views.uploadService, name='uploadService'),
    path('update_maincategory_of_brand/', views.update_maincategory_of_brand, name='update_maincategory_of_brand'),
    path('admin_add_whole_maincategory/', views.admin_add_whole_maincategory, name='admin_add_whole_maincategory'),
    path('admin_add_whole_subcatgory/', views.admin_add_whole_subcatgory, name='admin_add_whole_subcatgory'),
    path('update_product_maincategory/', views.update_product_maincategory, name='update_product_maincategory'),
    path('my-appliances/', views.my_appliances, name='my_appliances'),
    path('add-appliances/', views.add_appliances, name='add_appliances'),

    path('get-categories/', views.get_categories, name='get_categories'),
    path('search/',views.search_product),
    path('search-suggestions/', views.search_suggestions, name='search_suggestions'),
    path('filter/',views.web_filter),
    path('privacy-and-policy/',views.privacy_policy),
    path('return-and-refund-policy/',views.ReturnAndRefundPolicyPage),
    path('terms-and-condition/',views.TermsAndConditionsPage),
    path('shipping-policy/',views.ShippingPolicyPage),

    path('ajax/maincategories/', views.get_maincategories, name='get_maincategories'),
    path('ajax/servicecategories/', views.get_servicecategories, name='get_servicecategories'),
    path('ajax/categories/', views.get_ajax_categories, name='get_ajax_categories'),

    #Shopping
    path('offers/<str:cat>/',views.offers_page),
    path('product/<str:cat>/',views.product_pages),
    path('product/<str:mcat>/<str:cat>/',views.product_by_maincategory_category),
    path('product/<str:mcat>/<str:cat>/<str:scat>/',views.product_by_maincategory_category_subcategory),
    path('product-details/<str:name>-<int:id>/',views.product_detail),
    path('check-availability/',views.check_pincode_availability),

    path('add-to-cart/',views.add_to_cart),
    path('get-cart-data/',views.get_cart_data),
    path('update-cart/',views.update_cart),
    path('remove-from-cart/',views.remove_from_cart),
    path('cart/',views.cart_page),

    #shopping cart
    path('add-to-shopping-cart/',views.add_to_shopping_cart),
    path('get-cart-data/',views.get_cart_data),
    path('update-shopping-cart/',views.update_shopping_cart),
    path('remove-from-shopping-cart/',views.remove_from_shopping_cart),
    path('shopping-cart/',views.shopping_cart_page),
    path('shopping-checkout/',views.shopping_checkout_page),
    path('payment-summery/',views.payment_summery),

    #phonepay
    path('ordershoppingPage/',views.ordershoppingPage,name='ordershoppingPage'),
    path('check-payment-status/<str:tid>/',views.check_payment_status),
    path('confirmation/', views.show_confirmation, name='show_confirmation'),
    path('process_confirmation/', views.process_confirmation, name='process_confirmation'),

    
    path('wishlist/',views.wishlist_page),
    path('compare/',views.compare_page),
    path('checkout/',views.checkout_page),
    path('blog/',views.blog_page),
    path('blog-details/<str:ops>/',views.blog_details_page),
    
    path('about-us/',views.about_us),
    path('brands/',views.brand_page),
    path('contact-us/',views.contact_page),
    path('faq/',views.faq),
    path('delete-account/',views.delete_account),

    #Sitemap City
    path('sitemap_city/', backend.sitemap_city, name='sitemap_city'),
    path('add_sitemap_city/', backend.add_sitemap_city, name='add_sitemap_city'),
    path('update_sitemap_city/<int:id>/', backend.update_sitemap_city, name='update_sitemap_city'),
    path('delete_sitemap_city/<int:id>/', backend.delete_sitemap_city, name='delete_sitemap_city'),

    #Sub Category
    path('sitemap_keyword/', backend.sitemap_keyword, name='sitemap_keyword'),
    path('add_sitemapKeyword/', backend.add_sitemapKeyword, name='add_sitemapKeyword'),
    path('update_sitemapKeyword/<int:id>/', backend.update_sitemapKeyword, name='update_sitemapKeyword'),
    path('delete_sitemapKeyword/<int:id>/', backend.delete_sitemapKeyword, name='delete_sitemapKeyword'),

    #Sitemap Product
    path('sitemapProduct/', backend.sitemapProduct, name='sitemapProduct'),
    path('addsitemapProduct/', backend.addsitemapProduct, name='addsitemapProduct'),
    path('updatesitemapProduct/<int:id>/', backend.updatesitemapProduct, name='updatesitemapProduct'),
    path('deletesitemapProduct/<int:id>/', backend.deletesitemapProduct, name='deletesitemapProduct'),
    
    #sitemap front
    path('sitemap/', sitemap.sitemap_page, name='sitemap'),
    path('load-cities-ajax/', sitemap.load_cities_ajax, name='load_cities_ajax'),
    path('products/<str:ops>/<int:id>/', sitemap.sitemap_products, name='sitemap_products'),


    #User Dashboard
    path('login/',views.verify_user_by_otp),
    path('otp-verification/',views.otp_verification),
    path('signup/',views.signup),
    path('logout/',views.logout_page),
    # path('register/',views.register),
    path('my-account/',views.my_account),
    path('update-account/',views.update_account),
    path('my-booking/',views.my_booking),
    path('my-order/',views.my_order),
    path('my-order-details/<int:id>/',views.my_order_details),
    path('my-account-orders-details/',views.my_account_order_details),
    path('order-tracking/',views.order_tracking),
    path('payment-confirmation/',views.payment_confirmation),
    path('payment-failure/',views.payment_failure),
    path('find_5km_radius_technician/',views.find_5km_radius_technician),

    #Backend Operation Start Here

    path('admin-search/',backend.admin_search),
    #Image Upload
    path('prduct-store/',backend.product_store),
    path('admin-login/',backend.admin_login),
    path('admin-dashboard/',backend.admin_dashboard),


    #Slider1
    path('slider/',backend.slider_page),
    path('delete-slider/<int:id>/',backend.delete_slider),
    
    #Slider2
    path('slider2/',backend.slider_page2),
    path('delete-slider2/<int:id>/',backend.delete_slider2),
    
    #WebSlider
    path('webslider/',backend.webslider_page),
    path('delete-webslider/<int:id>/',backend.delete_webslider),

    #Maincategory
    path('supercategory/',backend.supercategory_page),
    path('add-supercategory/',backend.add_supercategory),
    path('update-supercategory/<int:id>/',backend.update_supercategory),
    path('delete-supercategory/<int:id>/',backend.delete_supercategory),

    #Maincategory
    path('maincategory/',backend.maincategory_page),
    path('add-maincategory/',backend.add_maincategory),
    path('update-maincategory/<int:id>/',backend.update_maincategory),
    path('delete-maincategory/<int:id>/',backend.delete_maincategory),

    #Category
    path('category/',backend.category_page),
    path('add-category/',backend.add_category),
    path('update-category/<int:id>/',backend.update_category),
    path('delete-category/<int:id>/',backend.delete_category),

    #Subcategory
    path('subcategory/',backend.subcategory_page),
    path('add-subcategory/',backend.add_subcategory),
    path('update-subcategory/<int:id>/',backend.update_subcategory),
    path('delete-subcategory/<int:id>/',backend.delete_subcategory),
    
    #Brand
    path('brand/',backend.brand_page),
    path('add-brand/',backend.add_brand),
    path('update-brand/<int:id>/',backend.update_brand),
    path('delete-brand/<int:id>/',backend.delete_brand),
         
    #Model Number
    path('get-models/', backend.get_models_by_brand, name='get_models_by_brand'),
    path('model-no/',backend.modelsNo_page),
    path('add-model-no/',backend.add_modelsNo),
    path('update-model-no/<int:id>/',backend.update_modelNo),
    path('delete-model-no/<int:id>/',backend.delete_modelNo),

    #Service
    path('service/',backend.service_page),
    path('add-service/',backend.add_service),
    path('update-service/<int:id>/',backend.update_service),
    path('duplicate-service/<int:id>/',backend.duplicate_service),
    path('delete-service/<int:id>/',backend.delete_service),
    
    #Color
    path('color/',backend.color_page),
    path('add-color/',backend.add_color),
    path('update-color/<int:id>/',backend.update_color),
    path('delete-color/<int:id>/',backend.delete_color),
    
    #Color
    path('size/',backend.size_page),
    path('add-size/',backend.add_size),
    path('update-size/<int:id>/',backend.update_size),
    path('delete-size/<int:id>/',backend.delete_size),
    
    #Slot
    path('slot/',backend.slot_page),
    path('add-slot/',backend.add_slot),
    path('update-slot/<int:id>/',backend.update_slot),
    path('delete-slot/<int:id>/',backend.delete_slot),

    #Booking
    path('booking/<str:ops>/',backend.booking_page),
    path('booking-details/<int:id>/',backend.booking_details),
    path('service-gallery/<int:bookingId>/<int:serviceId>/',backend.service_gallery),
    path('booking-confirmation/<int:booking>',views.booking_confirmation),
    path('my-booking-details/<int:id>/',views.my_booking_details),
    
    #Customer
    path('customer/',backend.customer_page),
    path('admin-search-customer/',backend.admin_search_customer),
    path('admin-view-customer/<int:id>/',backend.admin_view_customer),
    path('admin-delete-customer/<int:id>/',backend.admin_delete_customer),
    path('admin-delete-technician/<int:id>/',backend.admin_delete_technician),
    path('admin-view-customer-booking/<int:id>/<str:ops>/',backend.admin_view_customer_booking),
    path('admin-view-technician-booking/<int:id>/<str:ops>/',backend.admin_view_technician_booking),
    
    #Technician
    path('technician/',backend.technician_page),
    path('admin-search-technician/',backend.admin_search_technician),
    path('admin-view-technician/<int:id>/',backend.admin_view_technician),
    path('admin-add-technician/',backend.admin_add_technician),
    path('admin-update-technician/<int:id>/',backend.admin_update_technician),
    path('admin-verify-technician/<int:id>/<str:ops>/',backend.admin_verify_technician),
    #Product
    path('product/',backend.product_page),
    path('add-product/',backend.add_product),
    path('update-product/<int:id>/<int:pn>/',backend.update_product),
    path('duplicate-product/<int:id>/<int:pn>/',backend.duplicate_product),
    path('delete-product/<int:id>/',backend.delete_product),
    #contact
    path('admin-contact/',backend.admin_contact),

    #Admin Order
    path('admin-order/<str:ops>/',backend.admin_order),
    path('admin-order-details/<int:id>/',backend.admin_order_details),
    path('admin-change-order-status/<int:id>/<str:ops>/',backend.admin_change_order_status),
    
    #Delhivery
    path('download-label/<int:id>/',backend.add_shipment),
     
    #Blog
    path('admin-blog/',backend.admin_blog_page),
    path('admin-add-blog/',backend.admin_add_blog),
    path('admin-update-blog/<int:id>/',backend.admin_update_blog),
    path('admin-delete-blog/<int:id>/',backend.admin_delete_blog),

    #updating offers
    path('update-product-offers/<int:id>/<str:ops>/',backend.update_product_offers),
    path('download-service/',views.download_service_excel),
    path('upload-service/',api.upload_service_excel),

    #API Start Here
    path('app-filter-service/',api.app_filter_service),
    path('app-get-offers/',api.app_get_offers),
    path('app-get-service-maincategory/',api.app_get_service_maincategory),
    path('app-get-maincategory/',api.app_get_maincategory),
    path('app-get-category/',api.app_get_category),
    path('app-get-subcategory/',api.app_get_subcategory),
    path('app-get-brand/',api.app_get_brand),
    path('app-get-models/',api.app_get_models),
    path('app-get-color/',api.app_get_color),
    path('app-get-size/',api.app_get_size),
    path('app-get-time-slot/',api.app_get_time_slot),
    path('app-get-service/',api.app_get_service_list),
    path('app-get-product/',api.app_get_product),
    path('app-get-product-details/',api.app_get_product_details),
    path('app-get-product-by-sku/',api.app_get_product_by_sku),
    path('app-get-slider/',api.app_get_slider),
    path('app-get-slider2/',api.app_get_slider2),
    path('app-buyer-login/',api.app_buyer_login),
    path('app-buyer-register/',api.app_buyer_register),
    path('app-update-buyer-profile/',api.app_update_buyer),
    path('app-update-technician-profile/',api.app_update_technician),
    path('app-update-technician-address/',api.app_update_technician_address),
    path('app-accept-booking/',api.app_accept_booking),
    path('app-technician-register/',api.app_technician_register),
    path('app-add-booking/',api.app_add_booking),
    path('app-get-booking/',api.app_get_booking),
    path('app-get-booking-by-id/',api.app_get_booking_by_id),
    path('app-get-booked-service/',api.app_get_booked_service_list),
    path('app-update-booking/',api.app_update_booking),

    #technician booking
    path('app-get-technician-booking/',api.app_get_technician_booking),
    path('app-add-service-gallery/',api.app_add_service_gallery),
    path('app-get-service-gallery/',api.app_get_service_gallery),
    
    #address
    path('app-add-address/',api.app_add_address),
    path('app-get-address/',api.app_get_address),

    #wishlist                                    
    path('app-add-wishlist/',api.app_add_wishlist),
    path('app-send-otp/',api.send_otp_to_phone),
    path('app-get-wishlist/',api.app_get_wishlist),
    path('app-delete-wishlist/',api.app_delete_wishlist),

    #order
    path('app-add-order/',api.app_add_order),
    path('app-get-order/',api.app_get_order),
    path('app-get-order-details/',api.app_get_order_details),
    path('app-update-order-status/',api.app_update_order_status),
    path('app-search-product/',api.app_search_product),
    path('app-get-privacy-policy/',api.app_get_privacy_policy),
    path('app-add-review/',api.app_add_review),
    path('add-bulk-product/',backend.admin_add_bulk_product),
    
    #Sitemap
    path('sitemap.xml/',views.sitemap_page, name='sitemap_page'),

    #front operation
    path('categories/<str:cat>/', views.category_page, name='category_page'),
    path('services/', views.filtered_service_list, name='filtered_service_list'),
    path('<str:ops>/',views.ro_servive),
    path('<str:mcat>/<str:brand>/',views.model_list),
    path('<str:mcat>/<slug:brand>/<slug:modelno>/', views.service_list, name='service_list'),
   
]
handler404 = 'mainApp.views.custom_404_view'

# Serve static and media files correctly
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)