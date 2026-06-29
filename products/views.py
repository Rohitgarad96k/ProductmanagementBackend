from rest_framework import viewsets, filters
from rest_framework.pagination import PageNumberPagination
from .models import Product
from .serializers import ProductSerializer

class ProductPagination(PageNumberPagination):
    page_size = 10

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by('-created_at')
    serializer_class = ProductSerializer
    pagination_class = ProductPagination
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'product_code']
    
    def perform_create(self, serializer):
        data = serializer.validated_data
        gst_applicable = data.get('gst_applicable', False)
        gst_pct = data.get('gst_percentage', 0)
        gst_type = data.get('gst_type', '')

        cgst, sgst, igst = 0, 0, 0
        if gst_applicable:
            if gst_type == 'CGST+SGST':
                cgst = sgst = float(gst_pct) / 2
            elif gst_type == 'IGST':
                igst = float(gst_pct)
                
        serializer.save(cgst_percentage=cgst, sgst_percentage=sgst, igst_percentage=igst)

    # Add this right below perform_create in your ProductViewSet
    def perform_update(self, serializer):
        data = serializer.validated_data
        # Fallback to existing instance data if not provided in request
        gst_applicable = data.get('gst_applicable', serializer.instance.gst_applicable)
        gst_pct = data.get('gst_percentage', serializer.instance.gst_percentage)
        gst_type = data.get('gst_type', serializer.instance.gst_type)

        cgst, sgst, igst = 0, 0, 0
        if gst_applicable:
            if gst_type == 'CGST+SGST':
                cgst = sgst = float(gst_pct) / 2
            elif gst_type == 'IGST':
                igst = float(gst_pct)
                
        serializer.save(cgst_percentage=cgst, sgst_percentage=sgst, igst_percentage=igst)